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

# BOM

| Part | Qty | Unit Price | Total Price | Link | Total w/Shipping |
|---|---|---|---|---|---|
| ESP32 Dev Board (38-pin USB-C) | 1 | $8.00 | $8.00 | [DigiKey](https://www.digikey.com/en/products/detail/espressif-systems/ESP32-DEVKITM-1/13532113) | — |
| 5V 50N Electromagnet (25mm × 20mm) | 1 | $9.15 | $9.15 | [Harfington](https://www.harfington.com/products/p-1089988?variant=42124278137081) | — |
| DRV8872 / DRV8871 Motor Driver Breakout | 1 | $7.50 | $7.50 | [Adafruit](https://www.adafruit.com/product/3190) | — |
| AH49FNTR-G1 Linear Hall Effect Sensor | 64 | $0.58 | $37.12 | [DigiKey](https://www.digikey.com/en/products/detail/diodes-incorporated/AH49FNTR-G1/4470723) | — |
| Momentary Tactile Switch (6mm × 6mm) | 2 | $0.00 | $0.00 | Self sourced | — |
| Barrel Jack Extension (5.5 × 2.1mm) | 1 | $0.93 | $0.93 | [DigiKey](https://www.digikey.com/en/products/detail/ease-electronics/P0101E/21815929) | — |
| Power Supply (7.5V / Universal 36W, 5.5 × 2.1mm) | 1 | $15.90 | $15.90 | [Amazon](https://www.amazon.com/dp/B07N18XN84) | — |
| TMC2208 / TMC2209 Stepper Driver | 2 | $3.99 | $7.98 | [PiBot](https://www.pibot.com/stepper-motor-driver-tmc2208.html) | — |
| Nema 17 Pancake Stepper Motor (22.5mm) | 2 | $10.50 | $21.00 | [Amazon](https://www.amazon.com/dp/B0B93PNYCP) | — |
| Linear Rod (8mm × 250mm: shortRod) | 2 | $6.99 | $6.99 | [Amazon](https://www.amazon.com/dp/B0BNL4VVW4) | — |
| Linear Rod (8mm × 265mm: longRod) | 2 | $9.90 | $9.90 | [Surplus Select](https://www.surplusselect.com/products/lot-of-2-new-thomson-8mm-x-10-9-16-268mm-60-case-60-rockwell-c-linear-rod?variant=39749759369302) | — |
| Sleeve Bearing (8mm ID × 10mm OD × 15mm) | 2 | $7.39 | $7.39 | [Amazon](https://www.amazon.com/dp/B07SLYD55F?th=1) | — |
| Sleeve Bearing (8mm ID × 10mm OD × 6mm) | 6 | $6.59 | $6.59 | [Amazon](https://www.amazon.com/dp/B07SN3RBKW?th=1) | — |
| 2GT Timing Belt (6mm width, 5m roll) | 1 | $9.88 | $9.88 | [Walmart](https://www.walmart.com/ip/21105701557?selectedSellerId=101133943) | — |
| 2GT Belt Pulley (20 Teeth, 5mm ID) | 2 | $9.78 | $9.78 | [Vipih](https://vipih.com/products/2pcs-gt2-20t-5mm-bore-aluminum-timing-belt-pulley-for-3d-printer-parts?variant=40951511842981) | — |
| 2GT Idler Pulley (3mm ID, 9.7mm OD, 8.5mm H) | 12 | $5.28 per 5 × 3 | $15.84 | [eBay](https://www.ebay.com/itm/298328937413) | — |
| Neodymium Magnets (8mm × 2mm) | 32 | $7.99 | $7.99 | [Amazon](https://www.amazon.com/dp/B0CDH2HCV9?th=1) | — |
| M3 Button Head Screws (30mm/22mm/12mm/6mm) | 26 | $11.28 | $11.28 | [eBay](https://www.ebay.com/itm/297991716839) | — |
| M3 Washers (0.5mm thick) & M3 Heat-Set Inserts | 72 | $1.59 | $3.18 | [Zoro](https://www.zoro.com/zoro-select-flat-washer-for-screw-size-m3-stainless-steel-plain-finish-50-pk-m554200300001/i/G5323647/) | — |
| Rubber Feet (3mm ID × 12mm OD × 6mm H) | 4 | $6.26 | $6.26 | [Harfington](https://www.harfington.com/products/p-1487105?variant=47150958575865) | — |
| Raspberry Pi 5 (2GB RAM) | 1 | $77.99 | $77.99 | [Micro Center](https://www.microcenter.com/product/683269/product) | — |
| 2.4" SPI TFT LCD Display (240×320, ILI9341/ST7789) | 2 | $10.99 | $21.98 | [Waveshare](https://www.waveshare.com/2.4inch-lcd-module.htm) | — |
| EC11 Rotary Encoder Breakout Module | 1 | $2.90 | $2.90 | [DigiKey](https://www.digikey.com/en/products/detail/dfrobot/SEN0235/7597223) | — |
| 74HC4051 Multiplexer ICs (for 8×8 Hall matrix) | 1 | $3.50 | $3.50 | [DigiKey](https://www.digikey.com/en/products/detail/sparkfun-electronics/13906/6193600) | — |
| 74HC138 Multiplexer ICs (for 8×8 Hall matrix) | 1 | $1.95 | $1.95 | [TI](https://www.ti.com/product/SN74HC138/part-details/SN74HC138N) | — |
| WS2812B Addressable LED Strip (5V, 60 LEDs/m, 2m) | 1 | $2.75 | $2.75 | [AliExpress](https://www.aliexpress.us/item/3256808371099875.html) | — |
| 5V 3A Buck Converter (steps 7.5V down to 5V logic/LEDs) | 1 | $9.95 | $9.95 | [Adafruit](https://www.adafruit.com/product/1385) | — |
| Custom Main PCB Fabrication (5-pack via JLCPCB) | 1 | $160.00 | $160.00 | [JLCPCB](https://jlcpcb.com/user-center/orders/) | — |
| 2x20 Socket Riser Header | 1 | $1.95 | $1.95 | [Adafruit](https://www.adafruit.com/product/4079) | — |
| 1x8 Female Header Socket | 2 | $0.60 | $0.60 | [ProtoSupplies](https://protosupplies.com/product/header-female-1x8/) | — |
| MicroSD Card (32GB+ for Raspberry Pi OS & Stockfish) | 1 | $10.99 | $10.99 | [Amazon](https://www.amazon.com/dp/B08KSSXKYR?th=1) | — |
| **Total** | | | **$497.22** | | **$577.12** |

# Credits
[Inspiration video](https://www.youtube.com/watch?v=tLgXvUgsYmw)
--> [OG Github](https://github.com/JoshuaStanleyRobotics/ChessBot-V1/tree/main/)

I based my chessboard PCB off of his PCB structure, before adding on LEDs
I also took inspiration from how his pieces moved, using a similar gantry method.

I built off his project and made it more into a learning focused build, coding all the controller functions.

I learnt from his code how the gantry, but in my version I added all the learning functions but kept the movement method.

I coded most of the project myself, but used Claude for 20% of the code that was associated with all the threads, serial handshakes, debouncing, display drivers, and undo rollbacks in order to make sure that the chess logic and main loop never freezes. 

