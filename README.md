# PlayerBase
#### Description:

PlayerBase is a web application I created for my final project for CS50. The idea comes from my lifelong passion for football. Ever since I was a kid, I’ve always enjoyed learning about different players, comparing their skills, and discovering new talent from around the world. Because of that, I wanted to build something that reflected that interest: a platform where you can easily browse football players globally, look up their information, compare them side by side, and even contribute new players to the database.

I used Flask for routing, SQL for data storage, Jinja for templating and bootstrap for the styling. The goal was to continue what I learned from the CS50 course and what was the easiest for me.

The main file is app.py where I defined all the routes, this includes: the homepage, the players page, add a player, compare page and authentication for logging in and registering.
this file handles hashing and verifying passwords to keep account secure. It queries the database whenever players need to ebe displayed, searched, compared or added. When a user adds a new player, the add route checks for duplicates using the combination of full name, date of birth and club to prevent the database from becoming incosistent. I added pagination so thousands of players are not displayed at once. instead the players page loads 50 players at a time making it clean and responsive. app.py renders templates using Jinja.

The homepage displays a welcome message and a visual section to introduce the project. the players route loads a list of players, applies pagination processes search queries. the add route displays a form for adding players which is only for logged in users. The compare route loads one player you selected from the players dataset and it shows a dropdown where you can select the player you want to compare with, this then displays their attributes next to each other in a comparioson table. The login and register route handles user authentication, with hashed passwords stored safely in the database. the logout route clears the session and returns the user to the login page.

for the football player data, I used a CSV file containing thousands of real football players from around the world including: full name, date of birth, height, position, nationality, age and the club they play for.

In the templates folder I structured all the HTML files using a layout.html as a base. This contains the navbar, bootstrap imports flash messages and jinja content block. all the html pages extend the layout.html. I didnt have to repeat the same layout code on each page.

The indext.html introduces the users, its the homepage. the players.html displays the football player dataset in cards design using bootstrap to keep it clean and modern. I contemplated to use real images for all the players but since there are thousands of players and many players are also less known and do not have an image I used universal auto-generated avatar images with initials. this keeps the design consistnet.

On add.html logged in users can add new players to the database, I made the nationality and position dropdown choises to avoid inconsistent spelling and random values. I added the duplication check on this as explained above.

for login and registration users can create account to unlock the add a player feature, I wanted to add 'edit' and 'delete' functions too but I decided not to include it to avoid risk of users accidentally removing or overwriting data. I prefer to manage corrections and update manually.

throughout the development of the project I used CHATGPT and CS50 duck as a tool for guidance and support. It helped me understand specific problems and issues I was running  against. and get explanations when I was unsure about the best way to implement something. For example, I needed help figuring out how to handle such a large dataset inside a web application, how to design pagination properly, and how to structure my templates cleanly. It also helped me debug a few errors and think through design decisions such as using avatars instead of real player images.

This was my CS50 final project, and I am proud of how it turned out. combining my love for football with programming was amazing to do!!!

thank you.

 
