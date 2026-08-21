# SmartZimEdu

An e-learning platform built with Django.

## Project Overview

SmartZimEdu is a Django-based e-learning platform that connects students and instructors in one place.

Students can:

- Create an account and sign up  
- Browse the course catalog  
- Enroll in courses  
- Complete courses online

Instructors can:

- Create new courses  
- Manage and update their existing courses

## Setup Instructions

**Requirements:** Python 3.10–3.12. Some dependencies (`numpy`, `pandas`, `pillow`) don't ship prebuilt wheels for very new Python releases (e.g. 3.13+), which can cause `pip install` to fail trying to compile them from source. If you're on a newer Python and hit build errors, either install Python 3.12 for this project, or edit `requirements.txt` to remove the version pins on those three packages so `pip` can pick versions with wheels for your Python version.

**1\. Clone the repository**

git clone \<repository-url\>

cd SmartZimEdu

**2\. Create and activate a virtual environment**

macOS / Linux:

python \-m venv venv

source venv/bin/activate

Windows (Command Prompt):

python \-m venv venv

venv\\Scripts\\activate

Windows (PowerShell):

python \-m venv venv

.\\venv\\Scripts\\Activate.ps1

> If PowerShell blocks the script with an "execution policy" error, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that window, then retry.

**3\. Install the required packages**

pip install \-r requirements.txt

**4\. Apply migrations**

python manage.py migrate

**5\. Run the development server**

python manage.py runserver

**6\. Access the website**

Open a web browser and go to `http://127.0.0.1:8000/`.

## Running the Project

Once setup is complete, start the development server any time with:

python manage.py runserver

## Troubleshooting

**`ModuleNotFoundError: No module named 'django'`** — your virtual environment isn't activated (or wasn't created). Re-run step 2's activate command; your prompt should show `(venv)` before the path. Then confirm packages are installed with step 3.

## Additional Information

**Default Admin Login** (for local testing only):

- Email: `brandoneemupemhi@gmail.com`  
- Password: `0000`

>   
> ⚠️ Change or remove this account before deploying to production — credentials shouldn't be committed to a public repository long-term.  
