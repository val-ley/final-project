# Shark Evolution

**CISC-121 | Queen's University**

## 🎬 Demo Video



https://github.com/user-attachments/assets/a01d0a69-f977-48ca-b723-f7415ed091f5



[Watch the Project Demonstration](YOUR_VIDEO_LINK)

*Instructions: Replace the link above with your own 30–120 second demonstration video. Show your application in action and explain its main features. You can also upload your video directly by dragging and dropping it into the GitHub README editor.*

## 🌐 Live Application (Optional)

[Launch the Application](YOUR_APPLICATION_LINK)

*Instructions: If you have deployed your application on Hugging Face Spaces or another hosting platform, provide the link here. Otherwise, remove this section. Deployment is not required.*

## Project Description

Shark Evolution is a Python game developed using Pygame where you grow your weird collection of sharks. The goal of this game is to merge matching sharks to unlock new types of sharks while earning more coins. The game was heavily inspired by other Animal evolution games.

You as a player start with a single shipping box that when opened you obtain the lowest shark that you can later on merge with your other sharks. The game is basically and idle game with a small game loop. 

## Screenshots (Recommended)



*Figure 1: Main application interface.*

<img width="1000" height="600" alt="interface" src="https://github.com/user-attachments/assets/a1dd0aa8-67dc-4fde-b674-d4d7362478f2" />


*Figure 2: Shark collection and evolution menu.*
<img width="1000" height="600" alt="result" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />

*Figure 3: Upgrade menu.*
<img width="1000" height="600" alt="result" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />

*Instructions: Capture screenshots of your working application, drag and drop the images and the link will be generated automatically.*

## Features

- Shark Spawning: Shipping boxes appear periodically and can be clicked to spawn new sharks.
- Shark Dragging: Players can pick up and move sharks around the screen using their mouse.
- Shark Evolution: Two matching sharks can be merged to create the next evolution.
- Shark Collection: A collection menu displays discovered shark evolutions and their descriptions.
- Unlock System: New shark types are unlocked as players discover them through merging.
- Idle Coin Generation: Sharks automatically generate coins over time, with more advanced sharks producing more coins.
- Upgrade System: Players can spend coins to purchase upgrades, such as reducing the time between shipping box spawns.
- Interactive User Interface: Separate menus for sharks, upgrades, customization, and the notebook.
- Progression System: Players gradually improve their collection and earning potential by evolving sharks and purchasing upgrades.

*Instructions: List the main features that you have successfully implemented in your application.*

## Technologies Used

- Python.
- Pygame: Used to create the game.
- Random: Used to generate random shark movement destinations and shipping box positions.

## Installation and Running the Application

### Prerequisites

- Python 3
- Pygame
- Git

### Step 1: Clone the repository

`git clone YOUR_GITHUB_REPOSITORY_LINK`

### Step 2: Open the project folder

`pip install -r requirements.txt`

### Step 3: Install dependencies

`pip install pygame`

### Step 4: Run the application

`python main.py`

## Lessons Learned

While developing Shark Evolution, I learned how to use Pygame to create this sort of idle game with multiple systems working together. I gained experience with functions, dictionaries, lists, collision detecting, and game loops. For the first time I used the debug tool in vs-code similar to how we used google colab easy debugging tool in class.

One of the biggest challenges was organizing code across multiple Python files:
- main.py: Runs the game loop, and handles user input, and connects different files together.
- sharks.py: Manages shark creation, movement, dragging, merging, and unlocking new things.
- ui.py: Has most images, and manages buttons, menus, and displaying the information to the players.

It was especially hard to remember that you can't import for example ui.py in sharks.py if you have already imported sharks.py in ui.py. I had trouble figuring out what to do instead. The solution was to just have the variables in ui.py or have them as a variable in functions. I would complain about having multiple files since I thought it would be simpler to just have one main.py file but I believe it was still worth to have the separation since it made things just a bit more organized.

I also learnt how Python works. I'm more used to working in Godot and python is a lot simpler in making games. It was a challenge remembering how everything is drawn one after the other.

Another Lesson was implementing collision detection and dragging. I wanted sharks to merge only when the player releases them, instead of automatically merging whenever they collide while swimming on their own. This required changing how collision detection was triggered.

I also learned how to use delta time to make timers and coin generation independent of the game's frame rate. It was a challenge figuring out why my sharks would flash on and off. I learnt that you cannot have multiples of: "pygame.display.flip()".

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Click a shipping box | A normal shark spawns in its place | Successful | Pass |
| Drag a shark | Shark follows the mouse smoothly | Successful | Pass |
| Merge two matching sharks | Sharks evolve into the next shark type | Sharks merged unexpectedly while swimming | Fixed |
| Merge two different shark types | Sharks do not merge | Successful | Pass |
| Unlock a new shark evolution | New shark appears in the collection menu | Successful | Pass |
| Wait for shipping timer | A new shipping box spawns automatically | Successful | Pass |
| Purchase an upgrade with enough coins | Coins decrease and upgrade activates | Successful | Pass |
| Purchase an upgrade without enough coins | Purchase is prevented and button appears darkened | Button could still be clicked | Fixed |
| Sharks generate coins | Coin balance increases based on shark types | Successful | Pass |
| Close an open menu | Menu closes and gameplay resumes | Successful | Pass |
| Open a menu while dragging a shark | Sharks cannot be moved behind the menu | Sharks could still be dragged | Fixed |

## Opportunities

In the future, I would like to extend this application by:

- Adding more shark evolutions and rare shark species.
  - Why I didn't add this: drawing takes a while...
- Adding more purchasable upgrades with increasing prices.
  - Why I didn't add this: There's no saving option and the upgrades I can come up with require you to be away from the game awhile.
- Adding more hats or accessories.
  - Why I didn't add this: drawing takes a while...
- Adding a saving and loading system so players can keep their progress between sessions.
  - I don't even know where to start since I've never worked with something like that. But it would be a fun challenge.
- Adding achievements for discovering new sharks or a pop up where you can see the sharks description.
- Adding sound effects and background music to the game.
- Making a function that loads images with a lot less lines of code since right now half of my code is loading images.
  - Why I didn't add this: laziness. It works as it is and I am scared to touch it.

## Wins

I am particularly proud of creating the shark merging system and getting the different shark evolutions to work together. I enjoyed seeing the game slowly come to life and every new additional feature brought a bit of joy to my soul.

One achievement I am especially proud was figuring out how to drag the sharks and make them smoothly transition from one spot on the map to another. I was also proud of fixing small bugs like not allowing the sharks to merge while you were still holding them. 

My greatest achievement was finally fixing the issue with the flashing images since I genuinely could not figure out why that was happening.

Overall, this project helped me become more confident with Python, and with Pygame, especially when working with multiple files, debugging errors, and organizing larger programs.

## Acknowledgements

The following resources were used for guidance, learning, and inspiration during the development of Shark Evolution:

- [Stack Overflow – Pygame Error: No Video Mode Has Been Set](https://stackoverflow.com/questions/18905989/pygame-error-no-video-mode-has-been-set)
- [Cozy UI – Dobo UI (itch.io)](https://dobo-ui.itch.io/cozy-ui) – User interface asset refference.
- [Real Python – Python Comments Guide](https://realpython.com/python-comments-guide/)
- [GitHub Gist – MatthewJA](https://gist.github.com/MatthewJA/7544830)
- [Pygame Documentation – Display Module](https://www.pygame.org/docs/ref/display.html)
- [Stack Overflow – Difference Between pygame.display.update() and pygame.display.flip()](https://stackoverflow.com/questions/29314987/difference-between-pygame-display-update-and-pygame-display-flip)
- [PyTutorial – Pygame Display Flip Guide](https://pytutorial.com/python-pygame-display-flip-guide/)
- [YouTube Tutorial](https://www.youtube.com/watch?v=blLLtdv4tvo)
- [YouTube Tutorial](https://www.youtube.com/watch?v=DLsgEDn_bb0&t=5s)
- **Cat Evolution** by Tapps – Gameplay inspiration.
- My friend who helped me colour in the shark sprites and made a background song that I ended up not using(thank you for your sacrafice).
