import random
import pandas as pd
from django.db import transaction
from django.contrib.auth.hashers import make_password
from .models import User, StudentProfile
from labs.models import Group


def bulk_create_students_from_file(file_path, unit):
    """Robust version for your Excel file"""
    df = pd.read_excel(file_path)
    students = []
    skipped = 0

    with transaction.atomic():
        for _, row in df.iterrows():
            # Get student ID safely
            student_id_raw = row.get('REGISTRATION NUMBER')
            if pd.isna(student_id_raw):
                skipped += 1
                continue

            student_id = str(student_id_raw).strip()
            if student_id == '' or student_id.lower() == 'nan' or len(student_id) < 5:
                skipped += 1
                continue

            surname = str(row.get('SURNAME', '')).strip()
            other_names = str(row.get('OTHER NAMES', '')).strip()
            email = str(row.get('Email Address') or row.get('OFFICIAL E-MAIL', '')).strip()

            username = student_id.lower().replace('/', '_').replace(' ', '')

            try:
                user = User.objects.create_user(
                    username=username,
                    password=make_password(student_id),
                    first_name=other_names,
                    last_name=surname,
                    email=email if email and email != 'nan' else '',
                    is_admin=False,
                    is_lecturer=False
                )

                profile = StudentProfile.objects.create(
                    user=user,
                    student_id=student_id
                )
                students.append(profile)
            except Exception as e:
                skipped += 1
                continue

    # Auto create groups
    groups = auto_create_groups(students, unit)
    
    return students, groups, skipped


def auto_create_groups(students, unit):
    random.shuffle(students)
    groups_created = []
    for i in range(0, len(students), 2):
        if i + 1 < len(students):
            group = Group.objects.create(unit=unit)
            group.members.add(students[i], students[i + 1])
            groups_created.append(group)
    return groups_created