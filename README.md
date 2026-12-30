# AutoChess

<img width="869" height="632" alt="Screenshot 2026-12-24 at 1 43 17 PM" src="https://github.com/user-attachments/assets/09775068-c975-4c5d-8745-336c74fa5936" />

AutoChess is a robot that moves chess pieces with magnets under them to play against you! You make the move, and then the computer sends it to StockFish before the electronic magnets on a cartesian gantry move it. There'll be a few buttons to restart the game, undo a move, or light up best move, as well as a knob to select the elo of the bot, making it the perfect choice for learning chess over the board. An Oled screen will light up evaluating your moves and explaining why, making this a great choice of improvement for those who love playing over the board chess. 
The knob is on a rotary encoder that is used to set elo at start of match or set time control, while the other buttons serve these functions: restart, undo, TurnOnShowThreatenedSquares (turns led red for squares under threat of capture), HighLightBestMove, and end.

I've gotten really into chess recently, and made a chess computer on Arduino, which worked surprisingly well. A lot of my friends said it was cool, and this project felt like the logical next step in the progression of chess. I've been going to my school's chess club and other parks where pros play chess, and wanted to get better so I stood a chance against them. This is why I focused this project on teaching chess, making learning available and fun for all in such a cool machine. One LED holds the time controls and moves list, while the other grades your move as blunder, good, best, etc. and explains why, so you can learn the tactics and get better.

# 3D Model CAD
link: [Onshape](https://cad.onshape.com/documents/99b2a23a4d4e95cc70b59873/w/868cab19642e1d8d26c6c3b8/e/8cea04f014a49f1d84577f5b)

<img width="561" height="429" alt="Screenshot 2026-12-24 at 1 57 09 PM" src="https://github.com/user-attachments/assets/12a64e94-8382-4091-8851-b5f534563198" />

<img width="705" height="597" alt="Screenshot 2026-12-24 at 1 57 47 PM" src="https://github.com/user-attachments/assets/214b2c94-badd-4278-bb3c-f08ba4475954" />

# PCB

There are two PCBs on the project. One that's the actual chessboard with LEDs and sensors that tell a piece's location (and knows what color it is via switched polarities) so they can be moved by electromagnets under the board on a gantry. The other PCB is the control board with the buttons, rotary encoder, and displays.

# Control Board PCB

<img width="600" height="443" alt="Screenshot 2026-12-24 at 1 52 58 PM" src="https://github.com/user-attachments/assets/230d5c05-f8fc-4a33-94ce-fa3dd46e50b0" />

<img width="298" height="735" alt="Screenshot 2026-12-24 at 1 53 54 PM" src="https://github.com/user-attachments/assets/73036cc4-9b26-4eac-a23e-6fea032b357d" />

<img width="328" height="293" alt="Screenshot 2026-12-24 at 1 54 27 PM" src="https://github.com/user-attachments/assets/7377d122-665c-4294-9571-f9d88d13ec7d" />

# Chess Board PCB

<img width="859" height="850" alt="image" src="https://github.com/user-attachments/assets/018ad9b4-03e2-4922-beea-b2c14d9a37ab" />

<img width="1182" height="825" alt="image" src="https://github.com/user-attachments/assets/37f55288-ecb6-4de2-a9a7-8997991137c7" />

<img width="591" height="588" alt="image" src="https://github.com/user-attachments/assets/b27b288c-380d-41ff-b5d5-2176e24ca71d" />

<img width="591" height="593" alt="image" src="https://github.com/user-attachments/assets/b581048e-ed57-4c8c-b4e2-94872622571a" />

| Part | Qty | Unit Price | Total Price | Link | Total w/Shipping |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Chessboard PCB (JLCPCB, 5 pack, 300x300mm, pick 1.2mm thick) | 1 | $67.70 | $67.70 | [cart.jlcpcb.com](https://cart.jlcpcb.com/quote) |  |
| Control Panel PCB (JLCPCB, 5 pack, 71.25x180.25mm) | 1 | $10.20 | $10.20 | [cart.jlcpcb.com](https://cart.jlcpcb.com/quote) |  |
| Raspberry Pi 5 (1GB) | 1 | $45.00 | $45.00 | [canakit.com](https://www.canakit.com/raspberry-pi-5-1gb.html) |  |
| ESP32-WROOM Dev Board (USB-C) | 1 | $7.99 | $7.99 | [microcenter.com](https://www.microcenter.com/product/704601/inland-esp32-wroom-core-board-with-usb-c-wifi-bluetooth-dual-core-microcontroller-for-arduino) |  |
| MicroSD Card (32GB) | 1 | $6.99 | $6.99 | [microcenter.com](https://www.microcenter.com/product/658457/micro-center-32gb-microsdhc-card-class-10-flash-memory-card-with-adapter) |  |
| DRV8871 Motor Driver Breakout | 1 | $7.49 | $7.49 | [microcenter.com](https://www.microcenter.com/product/613664/adafruit-industries-drv8871-dc-motor-driver-breakout-board-36a-max) |  |
| M3 Nuts in printed hex pockets (replaces heat-set inserts) | 1 | $0.00 | $0.00 | included in the M3 screw kit |  |
| Keycaps for the key switches | 5 | $0.00 | $0.00 | 3D printed |  |
| Encoder knob | 1 | $0.00 | $0.00 | 3D printed |  |
| Power Supply (7.5V / Universal 36W, 5.5 x 2.1mm) | 1 | $15.90 | $15.90 | [amazon.com](https://www.amazon.com/dp/B07N18XN84) |  |
| Nema 17 Pancake Stepper Motor (22.5mm) | 2 | $10.50 | $21.00 | [amazon.com](https://www.amazon.com/dp/B0B93PNYCP) |  |
| Linear Rod (8mm x 250mm, 2 pack) | 1 | $6.99 | $6.99 | [amazon.com](https://www.amazon.com/dp/B0BNL4VVW4) |  |
| Sleeve Bearing (8mm ID x 10mm OD x 15mm) | 2 | $0.00 | $0.00 | 3D printed |  |
| Sleeve Bearing (8mm ID x 10mm OD x 6mm) | 6 | $0.00 | $0.00 | 3D printed |  |
| Neodymium Magnets (8mm x 2mm) | 1 | $7.99 | $7.99 | [amazon.com](https://www.amazon.com/dp/B0CDH2HCV9) |  |
| Linear Rod (8mm x 268mm, 2 pack) | 1 | $9.90 | $9.90 | [surplusselect.com](https://www.surplusselect.com/products/lot-of-2-new-thomson-8mm-x-10-9-16-268mm-60-case-60-rockwell-c-linear-rod) |  |
| 5V 50N Electromagnet (25mm x 20mm) | 1 | $9.59 | $9.59 | [walmart.com](https://www.walmart.com/ip/203167825) |  |
| Feet (12mm x 6mm, 3D print from the CAD) | 4 | $0.00 | $0.00 | 3D printed |  |
| M3 Button Head Screws, Nuts and Washers Kit (stainless, 6-20mm, pick M3 480pcs) | 1 | $9.21 | $9.21 | [aliexpress.us](https://www.aliexpress.us/item/3256806738728641.html) |  |
| 49E Linear Hall Sensor SOT-23 (30 pack, pick 30PCS) | 3 | $3.29 | $9.87 | [aliexpress.us](https://www.aliexpress.us/item/3256806643944307.html) |  |
| TMC2209

# Credits
[Inspiration video](https://www.youtube.com/watch?v=tLgXvUgsYmw)
--> [OG Github](https://github.com/JoshuaStanleyRobotics/ChessBot-V1/tree/main/)

I based my chessboard PCB off of his PCB structure, before adding on LEDs
I also took inspiration from how his pieces moved, using a similar gantry method.

I built off his project and made it more into a learning focused build, coding all the controller functions.

I learnt from his code how the gantry, but in my version I added all the learning functions but kept the movement method.

I coded most of the project myself, but used Claude for 20% of the code that was associated with all the threads, serial handshakes, debouncing, display drivers, and undo rollbacks in order to make sure that the chess logic and main loop never freezes. 

