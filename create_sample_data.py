import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gym_system.settings')
django.setup()

from accounts.models import CustomUser
from gym.models import MembershipPlan, Member, Payment, Attendance
from datetime import date, timedelta

def create_sample_data():
    print("Creating sample data...")
    
    # 1. Create Admin
    if not CustomUser.objects.filter(username='admin').exists():
        CustomUser.objects.create_superuser('admin', 'admin@example.com', 'adminpass', first_name='Super', last_name='Admin', is_admin=True)
        print("Admin user created (admin / adminpass)")
        
    # 2. Create Plans
    plan1, _ = MembershipPlan.objects.get_or_create(name='Basic Monthly', price=30.00, duration_days=30)
    plan2, _ = MembershipPlan.objects.get_or_create(name='Premium Annual', price=300.00, duration_days=365)
    
    # 3. Create Member
    if not CustomUser.objects.filter(username='member1').exists():
        user = CustomUser.objects.create_user('member1', 'member@example.com', 'memberpass', first_name='John', last_name='Doe', is_member=True)
        member = Member.objects.create(user=user, phone='1234567890', address='123 Main St', plan=plan1)
        print("Sample member created (member1 / memberpass)")
        
        # 4. Create Payments
        Payment.objects.create(member=member, amount=30.00, status='Paid', date=date.today() - timedelta(days=5))
        Payment.objects.create(member=member, amount=30.00, status='Pending')
        
        # 5. Create Attendance
        Attendance.objects.create(member=member, date=date.today() - timedelta(days=2))
        Attendance.objects.create(member=member, date=date.today() - timedelta(days=1))
        
    print("Sample data creation complete!")

if __name__ == '__main__':
    create_sample_data()
