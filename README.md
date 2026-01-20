# Split Keyboard DIY 

**Disclaimer**: I started this project primarily to learn how to solder. I had no clue about keyboards. Most of the steps described below I was doing for the first time. This is not a guide on how to build your own keyboard, I am just sharing my experience. If you see what could be improved, find a typo, or have a piece of advice, please let me know!

---

### Materials: 
- PLA plastic 
- 2 Raspberry Pi Pico microcontrollers (USB-C version)
- USB-C cable to connect "main" half to a computer
- TRRS Cable (4-core) to connect the halves 
- TRRS Jacks
- 54 diodes 
- 54 Gateron yellow switches 
- 54 blank PBT keycaps 
- Wires 
- Socket Head Cap Screw and corresponding Brass Inserts
- Solder 

### Tools: 
- 3D printer
- Soldering iron
- Tweezers 
- Hex key 
- Wire Stripper  

---

### The process: 

When I started, I had no idea what kind of keyboard I wanted. It really helped to browse [this github page](https://github.com/help-14/mechanical-keyboard?tab=readme-ov-file#ergonomics-keyboards) and look at different models other people had built. 

At the same time, I was deciding on a layout. On [this web](https://www.keyboard-layout-editor.com) you can play around and visualize your design. I wanted a smooth transition from a standard keyboard, so I opted for wider split and left the top number row. I’ve included my JSON file in the folder that you can upload to the website, if you would want to use my layout. 

![My layout](img/layout.jpg)

I did 3D modeling in Autodesk Fusion. The free version is more than enough, but keep in mind that measurements should be precise. My 3D model for printing is also available in the folder. If you are like me and have never worked with CAD software, be patient. That part was the hardest for me. The rest was pure fun! 

Also check out [this tool](https://ryanis.cool/dactyl/#manuform), it allows you to leverage 3D moddeling step and provides many configurations ready to print. It didn't work for me as I wanted flat design with 3-key thumb row directly under the main rows without diagonal offset. 

I snapped switches into place. They fit just perfectly. I am not a fan of clicking and loud switches, so I highly recommend Gateron Yellow, if you have similar preferences.

Finally, the part I started this project for: soldering matrix! I went for two microcontrollers, one per half. While it can be done with one mircocontroller, I saw more projects using two. 

Small tip: write down where you solder each row and each column on the microcontroller. It's definetely not necessary, but will come in handy when working on a software configuration. 

|  |  |
| :---: | :---: |
| ![Soldering in process](img/soldering_1.png) | ![Soldering in process](img/soldering_2.png) |

![Soldering in process](img/soldering_3.png)

---

### Software & Setup

That was all for the physical part. Next came programming, and in my case a bit of struggling with macOS. 

There are a few things to download: 
- Thonny to work with microcontrollers
- kmk_firmware from [github](https://github.com/KMKfw/kmk_firmware) kmk folder will be needed from there 
- The latest version from [official circuit python web](https://circuitpython.org/board/raspberry_pi_pico/)
- The matching library bundle from the [libraries page](https://circuitpython.org/libraries) adafruit_hid, adafruit_bus_device folders will be needed from there

When connecting the main Pico (usually the left one) to a laptop for the first time, hold the BOOTSEL button. Then drag and drop the uf2 file onto it. It will reappear in the system with a new name. If not there, create lib folder and move there kmk, adafruit_hid, adafruit_bus_device folders. Create a code.py file in the root directory. Custom the file to your layout, and ta-dah! All set! 

I’m not entirely sure what caused the issue, but my laptop didn't recognise the input device (keyboard) correctly. It kept showing *"The disk you attached was not readable by this computer"*. Here is how I fixed it: 
- Opened Disk Utility, clicked the View button in the top left, and selected "Show All Devices."
- Found the microcontroller (it was marked as "External" or "Not initialised")
- Selected it and clicked "Erase"
- Named it "CIRCUITPY", selected format MS-DOS (FAT), and Master Boot Record scheme

After that, I had the pleasure of experementing with the layout. I quickly realised that not everything I had planned turned out to be comfortable.

![Finally programming](img/prog_process.png)

The final result!

![Result!](img/result.png)

This was my first attempt, and I didn't expect to enjoy it that much. I am already thinking about building the next one... speaking about that. 

### Lessons learned and my growth points:

- I would place connecting cable in another place. Putting it on the inner sides doesn't allow using them close to each other 
- Definitely experiment with adding a trackboll!
- Making the next one wireless sounds like a great future challenge
- I would try to remember that if I want to use 1.5u or 1.25u keys on my keyboard, I have to leave more space on both sides when 3D modelling :D 

That's all from me. Build keyboards and have fun!