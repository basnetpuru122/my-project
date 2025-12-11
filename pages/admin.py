from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django import forms
from .models import Page, Banner, Testimonial, ContactMessage, ManpowerApplication, CompanyInfo, TeamMember

User = get_user_model()


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    """Page Admin"""
    list_display = ['title', 'page_type', 'is_active', 'created_at', 'updated_at']
    list_filter = ['page_type', 'is_active', 'created_at']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        ('Page Information', {
            'fields': ('title', 'slug', 'page_type', 'content', 'is_active')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords')
        }),
    )


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    """Banner Admin"""
    list_display = ['title', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'subtitle']
    list_editable = ['order', 'is_active']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    """Testimonial Admin"""
    list_display = ['name', 'company', 'rating', 'is_active', 'order', 'created_at']
    list_filter = ['rating', 'is_active', 'created_at']
    search_fields = ['name', 'company', 'content']
    list_editable = ['order', 'is_active']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Contact Message Admin"""
    list_display = ['name', 'email', 'subject', 'is_read', 'is_replied', 'created_at']
    list_filter = ['is_read', 'is_replied', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    
    actions = ['mark_as_read', 'mark_as_replied']
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"
    
    def mark_as_replied(self, request, queryset):
        queryset.update(is_replied=True)
    mark_as_replied.short_description = "Mark selected messages as replied"


@admin.register(ManpowerApplication)
class ManpowerApplicationAdmin(admin.ModelAdmin):
    """Manpower Application Admin"""
    list_display = ['full_name', 'email', 'position', 'experience_years', 'status', 'created_at']
    list_filter = ['status', 'position', 'created_at']
    search_fields = ['full_name', 'email', 'phone', 'skills']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone', 'date_of_birth', 'address', 'city')
        }),
        ('Application Details', {
            'fields': ('position', 'experience_years', 'education', 'skills', 'previous_employer')
        }),
        ('Documents', {
            'fields': ('resume', 'photo', 'id_proof')
        }),
        ('Status', {
            'fields': ('status', 'admin_notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    actions = ['mark_as_shortlisted', 'mark_as_interviewed', 'mark_as_accepted', 'mark_as_rejected']
    
    def mark_as_shortlisted(self, request, queryset):
        queryset.update(status='shortlisted')
    mark_as_shortlisted.short_description = "Mark as Shortlisted"
    
    def mark_as_interviewed(self, request, queryset):
        queryset.update(status='interviewed')
    mark_as_interviewed.short_description = "Mark as Interviewed"
    
    def mark_as_accepted(self, request, queryset):
        queryset.update(status='accepted')
    mark_as_accepted.short_description = "Mark as Accepted"
    
    def mark_as_rejected(self, request, queryset):
        queryset.update(status='rejected')
    mark_as_rejected.short_description = "Mark as Rejected"


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    """Company Info Admin"""
    list_display = ['company_name', 'email', 'phone', 'city', 'country']
    
    fieldsets = (
        ('Company Details', {
            'fields': ('company_name', 'tagline', 'description')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'mobile', 'fax')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code')
        }),
        ('Social Media', {
            'fields': ('facebook', 'twitter', 'instagram', 'linkedin', 'youtube')
        }),
        ('Other', {
            'fields': ('business_hours', 'logo', 'favicon')
        }),
    )


class TeamMemberAdminForm(forms.ModelForm):
    """Custom form for TeamMember with user account management"""
    
    # User account fields
    create_user_account = forms.BooleanField(
        required=False,
        initial=False,
        label='Create Login Account',
        help_text='Check this to create a user account for this team member'
    )
    user_email = forms.EmailField(
        required=False,
        label='Login Email',
        help_text='Email for user account login'
    )
    user_username = forms.CharField(
        required=False,
        max_length=150,
        label='Username',
        help_text='Username for login (leave blank to auto-generate from name)'
    )
    user_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput,
        label='Password',
        help_text='Password for user account (leave blank to keep existing)'
    )
    user_password_confirm = forms.CharField(
        required=False,
        widget=forms.PasswordInput,
        label='Confirm Password',
        help_text='Re-enter password to confirm'
    )
    is_staff_member = forms.BooleanField(
        required=False,
        initial=False,
        label='Staff Access',
        help_text='Allow access to admin panel'
    )
    
    class Meta:
        model = TeamMember
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # If editing existing team member with user account
        if self.instance.pk and self.instance.user:
            self.fields['create_user_account'].initial = True
            self.fields['create_user_account'].label = 'Has Login Account'
            self.fields['user_email'].initial = self.instance.user.email
            self.fields['user_username'].initial = self.instance.user.username
            self.fields['is_staff_member'].initial = self.instance.user.is_staff
            self.fields['user_password'].help_text = 'Leave blank to keep current password'
    
    def clean(self):
        cleaned_data = super().clean()
        create_account = cleaned_data.get('create_user_account')
        user_email = cleaned_data.get('user_email')
        user_password = cleaned_data.get('user_password')
        user_password_confirm = cleaned_data.get('user_password_confirm')
        
        # If creating new account, validate required fields
        if create_account and not self.instance.user:
            if not user_email:
                self.add_error('user_email', 'Email is required to create user account')
            if not user_password:
                self.add_error('user_password', 'Password is required to create user account')
        
        # Validate password confirmation
        if user_password and user_password != user_password_confirm:
            self.add_error('user_password_confirm', 'Passwords do not match')
        
        return cleaned_data
    
    def save(self, commit=True):
        team_member = super().save(commit=False)
        
        create_account = self.cleaned_data.get('create_user_account')
        user_email = self.cleaned_data.get('user_email')
        user_username = self.cleaned_data.get('user_username')
        user_password = self.cleaned_data.get('user_password')
        is_staff = self.cleaned_data.get('is_staff_member', False)
        
        if create_account:
            # Generate username from name if not provided
            if not user_username:
                user_username = team_member.name.lower().replace(' ', '_')
            
            # Create or update user account
            if team_member.user:
                # Update existing user
                user = team_member.user
                user.email = user_email
                user.username = user_username
                user.first_name = team_member.name.split()[0] if team_member.name else ''
                user.last_name = ' '.join(team_member.name.split()[1:]) if len(team_member.name.split()) > 1 else ''
                user.is_staff = is_staff
                
                # Update password if provided
                if user_password:
                    user.password = make_password(user_password)
                
                user.save()
            else:
                # Create new user
                user = User.objects.create(
                    username=user_username,
                    email=user_email,
                    first_name=team_member.name.split()[0] if team_member.name else '',
                    last_name=' '.join(team_member.name.split()[1:]) if len(team_member.name.split()) > 1 else '',
                    password=make_password(user_password),
                    is_staff=is_staff,
                    is_active=True
                )
                team_member.user = user
        
        if commit:
            team_member.save()
        
        return team_member


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    """Team Member Admin"""
    form = TeamMemberAdminForm
    list_display = ['name', 'position', 'email', 'has_user_account', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'position', 'bio', 'email']
    list_editable = ['order', 'is_active']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'bio', 'photo')
        }),
        ('Contact', {
            'fields': ('email', 'phone')
        }),
        ('User Account (Login Access)', {
            'fields': (
                'create_user_account',
                'user_email',
                'user_username',
                'user_password',
                'user_password_confirm',
                'is_staff_member'
            ),
            'description': 'Create or manage login credentials for this team member'
        }),
        ('Social Media', {
            'fields': ('linkedin', 'twitter', 'facebook')
        }),
        ('Display', {
            'fields': ('order', 'is_active')
        }),
    )
    
    def has_user_account(self, obj):
        """Display if team member has user account"""
        if obj.user:
            return f"✓ ({obj.user.username})"
        return "✗"
    has_user_account.short_description = 'Login Account'
