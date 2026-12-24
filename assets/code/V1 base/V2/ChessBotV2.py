import sys
import time
import threading
import queue
import argparse
import chess
import chess.engine
import serial

#SETUP

SERIAL_PORT = "/dev/ttyUSB0"
BAUD = 115200
STOCKFISH_PATH = "/usr/games/stockfish"
DEFAULT_TIME_CONTROL = "5+0"
MENU_OPTIONS = ["1. Play vs Bot","2. Play vs Human","3. Exit"]

#MATH ANALYSIS

def win_pct(cp):
    if cp is None:
        return 50.0
    return round(100 / (1 + 10 ** (-cp / 400)), 1) 

def fmt_eval(score):
    if score.is_mate():
        return f"M{score.mate()}"
    cp = score.score()
    return f"{cp/ 100:+.2f}"

def classify(cur_cp, prev_cp):
    if cur_cp is None or prev_cp is None:
        if cur_cp is None or prev_cp is None:
            return "Normal"
        delta = cur_cp - prev_cp
        if delta <= -300:
            return "Blunder"
        elif delta <= -100:
            return "Mistake"
        elif delta <= -50:
            return "Inaccuracy"
        elif delta >= 150:
            return "Brilliant"
        else:
            return "Good"

def threatened_squares(board, color):
    threats = set()
    for sq in chess.SQUARES:
        p = board.piece_at(sq)
        if p and p.color == color:
            attackers = board.attackers(not color, sq)
            defenders = board.attackers(color, sq)
            if attackers and (len(attackers) > len(defenders) or not defenders):
                threats.add(sq)
    return threats

# AI CODE - Movement inversion

def reverse_ops(ops):
    rev = []
    for op in reversed(ops):
        parts = op.strip().split()
        if not parts: continue
        cmd, args = parts[0], parts[1:]
        if cmd == "M":
            x, y = float(args[0]), float(args[1])
            rev.append(f"M {-x} {-y}")
        elif cmd == "G":
            state = args[0]
            rev.append("G 0" if state == "1" else "G 1")
        elif cmd == "Z":
            rev.append(f"Z {-float(args[0])}")
        else:
            rev.append(op)
    return rev

# AI CODE - Serial Bus Communication

class EspLink:
    def init(self, port, baud=115200, timeout=0.1):
        self.ser = serial.Serial(port, baud, timeout=timeout)
        self.lock = threading.Lock()
        self.rx_queue = queue.Queue()
        self.running = True
        self.t = threading.Thread(target=self._reader, daemon=True)
        self.t.start()

    def _reader(self):
        while self.running:
            if self.ser.in_waiting:
                try:
                    line = self.ser.readline().decode().strip()
                    if line: self.rx_queue.put(line)
                except Exception:
                    pass
            time.sleep(0.005)

    def send(self, msg):
        with self.lock:
            self.ser.write((msg + "\n").encode())

    def recv(self):
        try: return self.rx_queue.get_nowait()
        except queue.Empty: return None

    def flush(self):
        with self.lock:
            self.ser.reset_input_buffer()
            while not self.rx_queue.empty():
                self.rx_queue.get_nowait()

    def close(self):
        self.running = False
        self.t.join(0.5)
        self.ser.close()

# Clock

class Clock:
    def __init__(self, init_secs = 300, inc = 0):
        self.times = [float(init_secs), float(init_secs)]
        self.inc = float(inc)
        self.last_ts = None
        self.active_color = None

    def start(self, color):
        self.active_color = color
        self.last_ts = time.time()

    def switch(self):
        if self.active_color is None: return
        now = time.time()
        idx = 0 if self.active_color == chess.WHITE else 1
        self.times[idx] -= (now - self.last_ts)
        self.times[idx] += self.inc
        self.active_color = not self.active_color
        self.last_ts = now

    def update(self):
        if self.active_color is None: return
        now = time.time()
        idx = 0 if self.active_color == chess.WHITE else 1
        self.times[idx] -= (now - self.last_ts)
        self.last_ts = now

    def is_flagged(self):
        return self.times[0] <= 0 or self.times[1] <= 0

    def __str__(self):
        w = max(0, int(self.times[0]))
        b = max(0, int(self.times[1]))
        return f"W: {w//60:02d}:{w%60:02d}s | B: {b//60:02d}:{b%60:02d}s"

# AI CODE - Stockfish Analysis

class Analyzer:
    def __init__(self, engine_path):
        self.engine = chess.engine.SimpleEngine.popen_uci(engine_path)
        self.req_q = queue.Queue()
        self.res_q = queue.Queue()
        self.running = True
        self.t = threading.Thread(target=self._worker, daemon=True)
        self.t.start()

    def _worker(self):
        while self.running:
            try:
                board, depth = self.req_q.get(timeout=0.1)
            except queue.Empty:
                continue
            try:
                info = self.engine.analyse(board, chess.engine.Limit(depth=depth))
                self.res_q.put((board.fen(), info))
            except Exception:
                pass

    def request(self, board, depth=12):
        self.req_q.put((board.copy(), depth))

    def poll(self):
        res = None
        while not self.res_q.empty():
            res = self.res_q.get_nowait()
        return res

    def close(self):
        self.running = False
        self.t.join(0.5)
        self.engine.quit()

# CORE FUNCTIONS

class AutoChess:
    def __init__(self, link, play_engine, analyzer):
        self.link = link
        self.play_engine = play_engine
        self.analyzer = analyzer
        self.clock = Clock()
        self.op_history = []
        self.state = "MENU"

    def elo(self, val):
        self.play_engine.configure({"UCI_LimitStrength": True, "UCI_Elo": val})

    def tc(self, s):
        base, inc = map(int, s.split("+"))
        self.clock = Clock(base * 60, inc)

    def human_turn(self): 
        return self.board.turn == chess.White

    def new_game_state(self):
        self.board = chess.Board()
        self.op_history.clear()
        self.move_history.clear()
        self.state = "PLAY"

    def toast(self, msg):
        print(f"[!] {msg}")

    def begin_play(self):
        self.new_game_state()
        self.clock.start(chess.WHITE)

    def do_undo(self):
        if len(self.board.move_stack) < 2: return
        self.board.pop()
        self.board.pop()
        if self.op_history:
            last_ops = self.op_history.pop()
            for rev in reverse_ops(last_ops):
                self.link.send(rev)
                self._wait_confirm()

    def _wait(self, timeout = 2.0):
        t0 = time.time()
        while time.time() - t0 < timeout:
            line = self.link.recv()
            if line: return line
            time.sleep(0.005)
        return None

    def _wait_confirm(self):
        while True:
            res = self._wait(5.0)
            if res == "ACK" or res is None:
                break

    def service(self):
        self.clock.update()
        an = self.analyzer.poll()
        if an: pass

    def _record(self, move):
        self.board.push(move)
        self.move_history.append(move)
        self.clock.switch()
        self.analyzer.request(self.board)

    def _record(self, move):
        self.board.push(move)
        self.move_history.append(move)
        self.clock.switch()
        self.analyzer.request(self.board)

    def _handle_player_move(self, uci):
        """validate & commit move from uci"""
        try: 
            move = chess.Move.from_uci(uci)
            if move not in self.board.legal_moves:
                self.toast("Illegal Move!")
                return False
        except Exception:
            return False
        self._record(move)
        return True

    def bot_reply(self):
        result = self.play_engine.play(self.board, chess.engine.Limit(time=1.0))
        best = result.move
        self._record(best)
        suffix = "#" if self.board.is_checkmate() else ("+" if self.board.is_check() else "")
        self.link.send(best.uci() + suffix)
        self._wait_confirm()

    def finish_if_over(self):
        if self.board.is_game_over() or self.clock.is_flagged():
            self.state = "OVER"
            return True
        return False

    def _handle_input(self, cmd):
        if cmd == "quit":
            self.state = "EXIT"
        elif cmd == "undo":
            self.do_undo()
        elif self.state == "PLAY" and self.human_turn():
            if self._handle_player_move(cmd):
                if not self.finish_if_over():
                    self.bot_reply()
                self.finish_if_over()

    def confirm(self, prompt):
        val = input(f"{prompt} (y/n): ")
        return val.lower().startswith("y")

    def _draw(self):
        sys.stdout.write("\033[H\033[J")
        print(f"Status: {self.state} | {str(self.clock)}")
        print(self.board)
        print("\nCommands: [move, undo, quit]")

    def run(self):
        self.begin_play()
        while self.state != "EXIT":
            self.service()
            self._draw()
            i = input("cmd > ")
            self._handle_input(i)

def parse_args():
    """Parse command-line arguments for the chess bot."""
    p = argparse.ArgumentParser()
    p.add_argument("--port", default=SERIAL_PORT)
    p.add_argument("--baud", type=int, default=BAUD)
    p.add_argument("--elo", type=int, default=1300)
    p.add_argument("--tc", default=DEFAULT_TIME_CONTROL)
    return p.parse_args()


def main():
    """Start the chess bot and clean up resources on exit."""
    args = parse_args()
    play_engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)
    analyzer = Analyzer(STOCKFISH_PATH)
    link = EspLink(args.port, args.baud)
    bot = AutoChess(link, play_engine, analyzer)
    bot.elo(args.elo)
    bot.tc(args.tc)
    try:
        bot.run()
    finally:
        play_engine.quit()
        analyzer.close()
        link.close()


if __name__ == "__main__":
    main()
