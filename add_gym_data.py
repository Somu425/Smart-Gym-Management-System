import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gym_system.settings')
django.setup()

from gym.models import Trainer, Equipment

def add_data():
    print("Adding Trainers...")
    Trainer.objects.get_or_create(name="Arnold Schwarzenegger", specialty="Bodybuilding & Strength", phone="555-0101")
    Trainer.objects.get_or_create(name="Jillian Michaels", specialty="Cardio & Weight Loss", phone="555-0202")
    Trainer.objects.get_or_create(name="Bruce Lee", specialty="Martial Arts & Agility", phone="555-0303")
    Trainer.objects.get_or_create(name="Yoga Instructor Jane", specialty="Yoga & Flexibility", phone="555-0404")

    print("Adding Equipment...")
    Equipment.objects.get_or_create(name="Olympic Barbell 20kg", quantity=10, condition="Good")
    Equipment.objects.get_or_create(name="Squat Rack", quantity=5, condition="Good")
    Equipment.objects.get_or_create(name="Treadmill Model X", quantity=15, condition="Needs Maintenance")
    Equipment.objects.get_or_create(name="Dumbbell Set (5-100 lbs)", quantity=2, condition="Good")
    Equipment.objects.get_or_create(name="Rowing Machine", quantity=4, condition="Excellent")
    Equipment.objects.get_or_create(name="Leg Press Machine", quantity=2, condition="Good")
    Equipment.objects.get_or_create(name="Kettlebell Set", quantity=3, condition="Good")

    print("Data added successfully!")

if __name__ == '__main__':
    add_data()
