from django.db import models
from django.utils.text import slugify
from django.conf import settings


class Page(models.Model):
    """CMS Pages"""
    PAGE_TYPES = (
        ('home', 'Home'),
        ('about', 'About Us'),
        ('import', 'Import'),
        ('export', 'Export'),
        ('productions', 'Our Productions'),
        ('supplies', 'Supplies'),
        ('manpower', 'Manpower'),
        ('contact', 'Contact Us'),
        ('custom', 'Custom Page'),
    )
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    page_type = models.CharField(max_length=20, choices=PAGE_TYPES)
    content = models.TextField()
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Banner(models.Model):
    """Homepage banners/sliders"""
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='banners/')
    link_url = models.URLField(blank=True)
    link_text = models.CharField(max_length=100, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


class Testimonial(models.Model):
    """Customer testimonials"""
    name = models.CharField(max_length=200)
    company = models.CharField(max_length=200, blank=True)
    position = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    content = models.TextField()
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"Testimonial by {self.name}"


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    is_replied = models.BooleanField(default=False)
    admin_reply = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Message from {self.name} - {self.subject}"


class ManpowerApplication(models.Model):
    """Job applications for manpower services"""
    STATUS_CHOICES = (
        ('pending', 'Pending Review'),
        ('reviewing', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('interviewed', 'Interviewed'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )
    
    POSITION_CHOICES = (
        ('security', 'Security Guard'),
        ('driver', 'Driver'),
        ('housekeeper', 'Housekeeper'),
        ('office_assistant', 'Office Assistant'),
        ('technician', 'Technician'),
        ('labor', 'General Labor'),
        ('other', 'Other'),
    )
    
    # Personal Information
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    
    # Application Details
    position = models.CharField(max_length=50, choices=POSITION_CHOICES)
    experience_years = models.IntegerField(default=0)
    education = models.CharField(max_length=200)
    skills = models.TextField()
    previous_employer = models.CharField(max_length=200, blank=True)
    
    # Documents
    resume = models.FileField(upload_to='manpower/resumes/')
    photo = models.ImageField(upload_to='manpower/photos/')
    id_proof = models.FileField(upload_to='manpower/documents/', blank=True, null=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.position}"


class TeamMember(models.Model):
    """Team members"""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='team_member',
        help_text='Link to user account for login access'
    )
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    bio = models.TextField(help_text='Brief description about the team member')
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    linkedin = models.URLField(blank=True, help_text='LinkedIn profile URL')
    twitter = models.URLField(blank=True, help_text='Twitter profile URL')
    facebook = models.URLField(blank=True, help_text='Facebook profile URL')
    order = models.IntegerField(default=0, help_text='Lower numbers appear first')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Team Member'
        verbose_name_plural = 'Team Members'
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.position}"


class CompanyInfo(models.Model):
    """Company information for footer and contact page"""
    company_name = models.CharField(max_length=300, default='A.P. Enterprises Multi Productions & Supplies Company')
    tagline = models.CharField(max_length=500, blank=True)
    description = models.TextField()
    
    # Contact Information
    email = models.EmailField(default='info@apmc.com.np')
    phone = models.CharField(max_length=20)
    mobile = models.CharField(max_length=20, blank=True)
    fax = models.CharField(max_length=20, blank=True)
    
    # Address
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default='Nepal')
    postal_code = models.CharField(max_length=20)
    
    # Social Media
    facebook = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    
    # Business Hours
    business_hours = models.TextField(default='Mon-Fri: 9:00 AM - 6:00 PM\nSat: 10:00 AM - 4:00 PM')
    
    # Logo
    logo = models.ImageField(upload_to='company/', blank=True, null=True)
    favicon = models.ImageField(upload_to='company/', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Company Information'
        verbose_name_plural = 'Company Information'
    
    def __str__(self):
        return self.company_name
