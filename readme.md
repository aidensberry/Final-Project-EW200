# Awesome Archer 
Made by Aiden Berry
### Mission of the game:
In this game, you control and archer who is being attacked by wave after wave of ferocious zombies. Your goal is to survive as long as possible, and kill as many zombies as you can. When every zombie is killed, a new wave of zombies rush at you, with every wave getting larger and larger.

### How to play:
You control the archers movements with the arrow keys and the space bar. The space bar makes him jump and the arrow keys allow him to move along the ground. To kill the zombies, you shoot by pressing the mouse button, and pointing the arrow towards the zombies. The arrows fly at a trajectory, and you can only fire 2 per second.


### Acheivements:
* Mouse Master - the arrow is shot at where the mouse is, and to shoot you push the mouse button
* Keyboard King - Pushing the left and right arrow keys moves the archer left or right. Also, pressing the spacebar allows the archer to jump
* Tiler - In make_backround.py, I use the blockPack_tilesheet.png tilesheet to construct the background of the game.
* Sound Blaster - There are fun (to me) sound effects for both the archer's death and the zombies death.
* Level Up - My game has the feature of every time that you kill every zombie another wave comes, but the waves get bigger and bigger each time, so the game gets harder and harder each time. (REF final_project.py lines 91/92)
* Points-r-us -  The player score is tracked, and is based off of time (ticks) and zombie kills. (REF line 85, 124). The score is then displayed when you die (Line 128)
* Physical -  The physics included was gravity, to bring him back down after jumping. This was displayed in the archer's jumps. This is present in the Update function in archer.py. I also used gravity in the arrows
* Tricky Trig - The trig used in my game is based on where the mouse is, and figuring out the angle that the mouse is. I used arctangent of the mouse position to get the angle, and then used the sin (vertical component), to determine the vy of the arrows. (REF finalgame.py lines 50-59)
* Shooter - I use the archer's arrows to kill the zombies. I made them sprites, and only allow two to be shot per second using a spritegroup
* Tick Tock - I use time as one component of the player's final score, with zombie kills being the other factor
* Fancy Fonts - I use the font "orange juice" for the loading screen and exit screen of my game
* The Walls are Hard - In archer.py and zombie.py, I hard coded the floors in, so that the sprites cannot just go right into the floors. Also they cannot hit the left and right walls of the screen.
* Great Graphics - For the archer, when you hit left, the image switches to the archer image facing to the left, and vice versa for the right (REF archer.py lines 27-34)
