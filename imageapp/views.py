from django.shortcuts import render, redirect
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import HttpResponse
from PIL import Image, ImageOps, ImageFilter
from .forms import ImageUploadForm
from .models import UploadedImage
import io

def upload_image(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image_record = form.save(commit=False)
            image_record.save()

            # Get filter choice
            filter_choice = request.POST.get('filter_choice', 'gray')

            # ? Open the image correctly for Pillow
            with default_storage.open(image_record.original_image.name, 'rb') as f:
                img = Image.open(f).convert('RGB')

            # ? Apply the filter to the Pillow image
            processed_image = apply_filter(img, filter_choice)

            # Save processed image to memory
            image_io = io.BytesIO()
            processed_image.save(image_io, format='JPEG')
            image_content = ContentFile(image_io.getvalue(), 'processed.jpg')
            image_record.processed_image.save('processed.jpg', image_content)
            image_record.save()

            # Return confirmation and preview
            return render(request, 'imageapp/upload.html', {
                'form': ImageUploadForm(),  # fresh form
                'success': True,
                'filename': image_record.original_image.name,
                'filter': filter_choice,
                'processed_image_url': image_record.processed_image.url,
                'original_image_url': image_record.original_image.url,
            })
    else:
        form = ImageUploadForm()
    return render(request, 'imageapp/upload.html', {'form': form})

def apply_filter(image, filter_choice):
    if filter_choice == 'gray':
        return ImageOps.grayscale(image)
    elif filter_choice == 'sepia':
        # Quick way to do a sepia
        gray = ImageOps.grayscale(image)
        sepia = ImageOps.colorize(gray, (30, 20, 10), (220, 200, 180))
        return sepia
    elif filter_choice == 'poster':
        # Example: reduce to a smaller color palette (simple posterize)
        return ImageOps.posterize(image, bits=2)
    elif filter_choice == 'blur':
        return image.filter(ImageFilter.BLUR)
    elif filter_choice == 'edge':
        return image.filter(ImageFilter.FIND_EDGES)
    elif filter_choice == 'solar':
        return ImageOps.solarize(image, threshold=128)
    else:
        # Default
        return image

def image_detail(request, pk):
    image_record = UploadedImage.objects.get(pk=pk)
    return render(request, 'imageapp/detail.html', {'image': image_record})
