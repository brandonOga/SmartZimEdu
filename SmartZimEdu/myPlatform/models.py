from django.db import models
from django.urls import reverse
from django.template.defaultfilters import slugify
from django.core.validators import FileExtensionValidator

class OurTeam(models.Model):
    order = models.PositiveIntegerField(default=0)
    profileImage = models.ImageField(upload_to='static/Images', blank=True, null=True)
    fullName = models.CharField(max_length=100)
    memberPosition = models.CharField(max_length=100, null = True)
    biography = models.TextField(null=True, blank=True)
    twitterHandle = models.URLField(blank=True)
    facebookHandle = models.URLField(blank=True)
    linkedInHandle = models.URLField(blank=True)
    
   
    
    def __str__(self):
        return self.fullName
    
    class Meta:
        ordering = ['order']
    
    def get_absolute_url(self):
        """Returns the url to access a particular team instance."""
        return reverse('team-detail', args=[str(self.id), self.slug])
    
class Testimonial(models.Model):
    featuredImage = models.ImageField(upload_to='static/Images', blank=True, null=True)
    fullName =  models.CharField(max_length =  100)
    testimonial = models.TextField(null = True, blank=True )
    date = models.DateField(null = True, blank=True)
    
    def __str__(self):
       return self.fullName + ", " + str(self.date)
    
   