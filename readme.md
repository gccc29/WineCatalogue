# Wine catalogue

This is a simple CLI-based app to keep track of your wine.

## Wine locations

It's set up to have 5 locations:

- Left wine fridge
- Right wine fridge
- Main kitchen fridge
- Wine rack
- On the floor

These are totally arbitrary and made up for the sake of testing the app so I could practice decision making logic and input from the terminal.

## Wine details

The following details are recorded for each wine:

- name
- grape varietal
- year
- region/country of origin
- cost
- location it will be stored (as above)

## Functions

You can choose from the command line to:

- add a wine (it will ask sequentially for all the above details)
- remove a wine
- show a list of the wines, which are displayed by location
- exit the app

## The Database

This is a very simple app for the sake of practicing with Python and sqlite.  It creates and uses an sqlite database with two tables, one for wine and one for locations with location_id as the foreign key.  I didn't write a function to change the location of a wine but it wouldn't be hard.

