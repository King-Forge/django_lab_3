# Django specific settings
import inspect
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
from django.db import connection
# Ensure settings are read
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from related_objects.models import *
from datetime import date


# Your code starts from here:
# 1. Get the user information about learner David
# should use filter here, but test data set only has one 'David'
learner_david = Learner.objects.get(first_name='David')
print('1. Get user information about learner "David" forward.')
print(f'{learner_david.first_name} {learner_david.last_name} {learner_david.dob}')

# 2. Get learner David information from user
user_david = User.objects.get(first_name='David')
print('2. Get user information about learner "David" backward.')
print(f'{user_david.learner.first_name} {user_david.learner.last_name} {user_david.learner.dob}')

# 3. Get all learners for Introduction to Python course
python_learners = Course.objects.get(name='Introduction to Python').learners.all()
print('3. Get all learners for "Introduction to Python" course.')
print(python_learners)

# 4. Check the occupation list for the courses taught by instructor Yan
occupation_set = set()
yan_courses = Course.objects.filter(instructors__first_name='Yan')
for course in yan_courses:
    for learner in course.learners.all():
        occupation_set.add(learner.occupation)
print('4. List unique occupations for instructor "Yan\'s" learners.')
print(occupation_set)

# 5. Check which courses the developer learners are enrolled in Aug, 2020
enrollments_set = set()
aug_2020_enrollments = Enrollment.objects.filter(
    date_enrolled__year=2020,
    date_enrolled__month=8,
    learner__occupation='developer')
for enrollment in aug_2020_enrollments:
    enrollments_set.add(enrollment.course.name)
print('5. Get all courses with developers enrolled in August 2020.')
print(enrollments_set)