## Plant Quizzes

This repo contains the files for my first capstone project from the 2021 Springboard Software Engineering Bootcamp. It contains the code for a web app that provides quizzes to test the user's ability to recognize images of plants.

There is no longer a live version of this app. When it existed, it had the features described below.

### Website Content

The core of the website is the set of quizzes that a person can take. Each quiz shows ten images of plants with four choices from which to select the correct common name for the plant. When the user submits the quiz, the total number correct is calculated, and the pictures are shown again with the correct common name. Under each picture is a link to a detail page fore each plant.

Users who are not signed in may pick from five quizzes; users who create an account can pick from any available quizzes. Initially, 17 quizzes are in the database. Users who take more than 10 different quizzes may request the creation of another quiz, with plants from a family the user selects.

Signed-in users have other benefits. They can view a list of all the quizzes they have tried, with the latest score and average score on each quiz. In addition, they can view a page with all the plants they have seen on a quiz for further study. There is also a page for each plant with details about the plant and links to Wikipedia and Google searches for even more information.

### Information Source

Information to create the quizzes comes from https://trefle.io/, which is an API that provides botanical data gathered from a variety of sources such as the USDA and Wikimedia.

Quiz questions come from the results of a search for plants (a specific category available in the API) filtered to include only ones with an image URL and a common name. If the quiz is for a specific plant family, the results are also filtered to include only ones from that family. Wrong answers come from the common names of plants in the search results that were not randomly selected for the quiz. 

### Technology Stack

The plant quizzes and user data are stored in a PostgreSQL database. The database schema is [here](schema.PNG). 

SQLAlchemy is the ORM connecting the database to the Flask app. 

The website is a Flask app. Forms use WTForms and password encryption uses Bcrypt. All of the pages are served with jinja2 templates. 

On the frontend, the Materialize framework (https://materializecss.com)  takes care of most of the styling.

If you're curious, [proposal.md](proposal.md) has more details on the original plan.

### To Use Locally

- Install Python 3.13 and PostgreSQL, then clone this repo.
- Create PostgreSQL databases named `plant_quizzes` and `plant_quizzes_test`.
- Copy `.test-database.ini.example` to `.test-database.ini` (for example, with `Copy-Item .test-database.ini.example .test-database.ini`) and set your local PostgreSQL connection details there. This file is ignored by Git; test modules load it automatically, including when started with PyCharm's gutter run button. Existing `PGHOST`, `PGPORT`, `PGUSER`, or `PGPASSWORD` environment variables take precedence.
- In PyCharm, use the project root as the test run configuration's working directory because some tests load CSV fixtures by relative path.
- Tests always target `plant_quizzes_test` and drop/recreate its tables, so never point the test configuration at a database with data you need to keep.
- From the project root, create and activate a virtual environment using Python 3.13.
- Install the locked dependencies with `python -m pip install -r requirements.txt`.
- Make sure `DATABASE_URL` points to `plant_quizzes` before running `python seed.py`. The seed script drops and recreates tables in the configured database.
- Start the app from the project root with `flask --app app run`.