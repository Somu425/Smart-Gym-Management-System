from django.contrib import admin
from .models import MembershipPlan, Member, Payment, Attendance, Trainer, Equipment

admin.site.register(MembershipPlan)
admin.site.register(Member)
admin.site.register(Payment)
admin.site.register(Attendance)
admin.site.register(Trainer)
admin.site.register(Equipment)
