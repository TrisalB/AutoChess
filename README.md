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
| TMC2209 Stepper Driver (MKS) | 2 | $5.15 | $10.30 | [aliexpress.us](https://www.aliexpress.us/item/3256806770475420.html) |  |
| 2.4in SPI Display ILI9341 (240x320, 8 pin) | 2 | $7.75 | $15.50 | [aliexpress.us](https://www.aliexpress.us/item/3256813433288043.html) |  |
| 2GT Timing Belt (6mm wide, 5m) | 1 | $5.83 | $5.83 | [aliexpress.us](https://www.aliexpress.us/item/2251832625518193.html) |  |
| 2GT Pulley (20 teeth, 5mm bore, 6mm belt) | 2 | $1.26 | $2.52 | [aliexpress.us](https://www.aliexpress.us/item/3256810400041633.html) |  |
| 2GT Smooth Idler (3mm bore, 5 pack) | 3 | $3.19 | $9.57 | [aliexpress.us](https://www.aliexpress.us/item/3256813368595550.html) |  |
| 5V Buck Converter (Mini560, pick 5V) | 1 | $2.27 | $2.27 | [aliexpress.us](https://www.aliexpress.us/item/3256812275892714.html) |  |
| MX Key Switches (10 pack) | 1 | $2.95 | $2.95 | [aliexpress.us](https://www.aliexpress.us/item/3256812094633334.html) |  |
| JST SH 1.0mm Cable, 10 pin (single head, 30cm, 10 pack) | 1 | $6.49 | $6.49 | [aliexpress.us](https://www.aliexpress.us/item/3256804098040339.html) |  |
| JST SH 1.0mm Cable, 6 pin (single head, 30cm, 10 pack) | 1 | $4.15 | $4.15 | [aliexpress.us](https://www.aliexpress.us/item/3256804098040339.html) |  |
| SK6812MINI-E Reverse Mount LED | 70 | $0.0654 | $4.58 | [lcsc.com](https://www.lcsc.com/product-detail/C5149201.html) |  |
| Rotary Encoder (EC11E type) | 1 | $2.41 | $2.41 | [lcsc.com](https://www.lcsc.com/product-detail/C370970.html) |  |
| 74HC138PW Decoder (TSSOP-16) | 5 | $0.1382 | $0.69 | [lcsc.com](https://www.lcsc.com/product-detail/C47455.html) |  |
| 74HC4051PW Multiplexer (TSSOP-16) | 5 | $0.1855 | $0.93 | [lcsc.com](https://www.lcsc.com/product-detail/C5645.html) |  |
| SN74AHCT1G125 Level Shifter | 5 | $0.1342 | $0.67 | [lcsc.com](https://www.lcsc.com/product-detail/C7484.html) |  |
| AO3401A P-Channel MOSFET | 10 | $0.0795 | $0.80 | [lcsc.com](https://www.lcsc.com/product-detail/C15127.html) |  |
| JST SH Plug, 10 pin (SM10B) | 3 | $0.4353 | $1.31 | [lcsc.com](https://www.lcsc.com/product-detail/C160409.html) |  |
| JST SH Plug, 6 pin (SM06B) | 5 | $0.6651 | $3.33 | [lcsc.com](https://www.lcsc.com/product-detail/C160405.html) |  |
| 100nF Capacitor 0603 | 100 | $0.0043 | $0.43 | [lcsc.com](https://www.lcsc.com/product-detail/C14663.html) |  |
| 1nF Capacitor 0603 | 100 | $0.0042 | $0.42 | [lcsc.com](https://www.lcsc.com/product-detail/C100040.html) |  |
| 22uF Capacitor 0805 | 20 | $0.045 | $0.90 | [lcsc.com](https://www.lcsc.com/product-detail/C45783.html) |  |
| 10uF Capacitor 0805 | 20 | $0.0222 | $0.44 | [lcsc.com](https://www.lcsc.com/product-detail/C15850.html) |  |
| 10k Resistor 0603 | 100 | $0.0014 | $0.14 | [lcsc.com](https://www.lcsc.com/product-detail/C25804.html) |  |
| 330 ohm Resistor 0603 | 100 | $0.0014 | $0.14 | [lcsc.com](https://www.lcsc.com/product-detail/C23138.html) |  |
| 100 ohm Resistor 0603 | 100 | $0.0014 | $0.14 | [lcsc.com](https://www.lcsc.com/product-detail/C22775.html) |  |
| 2x20 Female Socket | 1 | $0.4328 | $0.43 | [lcsc.com](https://www.lcsc.com/product-detail/C132132.html) |  |
| 1x8 Female Header Socket (5 pack) | 5 | $0.116 | $0.58 | [lcsc.com](https://www.lcsc.com/product-detail/C27438.html) |  |
| DC Power Jack (5.5mm, 10 pack) | 10 | $0.0539 | $0.54 | [lcsc.com](https://www.lcsc.com/product-detail/C16214.html) |  |
| Momentary Tactile Switch (6mm x 6mm) | 2 | $0.00 | $0.00 | self sourced |  |
| Shipping: JLCPCB, both boards together, DHL Express DDP (estimate) | 1 | $37.73 | $37.73 |  |  |
| Shipping: LCSC | 1 | $9.74 | $9.74 |  |  |
| Shipping: AliExpress idlers and pulleys | 1 | $8.69 | $8.69 |  |  |
| Shipping: Surplus Select | 1 | $6.66 | $6.66 |  |  |
| Shipping: CanaKit (estimate) | 1 | $9.95 | $9.95 |  |  |
| Shipping: AliExpress allowance, in case the free shipping offer does not combine (estimate) | 1 | $5.00 | $5.00 |  |  |
| Duty on the LCSC order (estimate) | 1 | $6.00 | $6.00 |  |  |
| Duty on the JLCPCB order, 35% (estimate) | 1 | $27.27 | $27.27 |  |  |
| NYC sales tax 8.875% (on everything except JLCPCB) |  |  | $20.98 |  |  |
| **Total** |  |  | **$314.28** |  | **$446.30** |
# Credits
[Inspiration video](https://www.youtube.com/watch?v=tLgXvUgsYmw)
--> [OG Github](https://github.com/JoshuaStanleyRobotics/ChessBot-V1/tree/main/)

I based my chessboard PCB off of his PCB structure, before adding on LEDs
I also took inspiration from how his pieces moved, using a similar gantry method.

I built off his project and made it more into a learning focused build, coding all the controller functions.

I learnt from his code how the gantry, but in my version I added all the learning functions but kept the movement method.

I coded most of the project myself, but used Claude for 20% of the code that was associated with all the threads, serial handshakes, debouncing, display drivers, and undo rollbacks in order to make sure that the chess logic and main loop never freezes. 

