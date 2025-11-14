# Django Image Processing (AWS EC2 + S3)

A Django-based web application that lets users upload images, apply filters, and download processed results.  
The app was deployed on AWS EC2 and uses AWS S3 to store original and processed images.

Originally built as a course project for CIS 4517/5517 (Cloud Computing) at Temple University.

## Features

- Web portal to upload image files (e.g., JPEG, PNG)
- Multiple server-side filters implemented with Pillow:
  - Grayscale
  - Sepia
  - Posterization
  - Blur
  - Edge detection
  - Solarization
- Storage of original and processed images in an S3 bucket
- Result page showing:
  - File name and selected filter
  - Original and processed image preview
  - Download link for the processed image

## Tech Stack

- Python, Django  
- Pillow (PIL) for image processing  
- AWS EC2 for hosting  
- AWS S3 for storage  
- django-storages, boto3 for S3 integration  

## Project Structure

```text
.
├── imageapp/
│   ├── templates/imageapp/
│   │   ├── upload.html
│   │   └── detail.html
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── mysite/
│   ├── settings.py
│   └── urls.py
├── manage.py
├── requirements.txt
└── CIS_4517_Image_Processing_Report.pdf
```

## How to Run Locally
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

python -m venv .venv
.\.venv\Scripts\activate   # Windows

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open:
```text
http://127.0.0.1:8000/
```

## Report
For more details on the architecture and implementation, see:
* `CIS_4517_Image_Processing_Report.pdf`

## Author
Zuzanna Bąk
M.S. Computational Data Science, Temple University zuzanna.bak@temple.edu