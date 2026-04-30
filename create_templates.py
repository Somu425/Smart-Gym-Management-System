import os

base_dir = os.path.dirname(os.path.abspath(__file__))

templates = {
    "accounts/admin_login.html": """{% extends 'base.html' %}
{% block header %}Admin Login{% endblock %}
{% block content %}
<div class="form-container">
    <form method="POST">
        {% csrf_token %}
        <div class="form-group">
            <label>Username</label>
            <input type="text" name="username" required>
        </div>
        <div class="form-group">
            <label>Password</label>
            <input type="password" name="password" required>
        </div>
        <button type="submit" class="btn btn-primary">Login as Admin</button>
    </form>
</div>
{% endblock %}
""",

    "accounts/member_login.html": """{% extends 'base.html' %}
{% block header %}Member Login{% endblock %}
{% block content %}
<div class="form-container">
    <form method="POST">
        {% csrf_token %}
        <div class="form-group">
            <label>Username</label>
            <input type="text" name="username" required>
        </div>
        <div class="form-group">
            <label>Password</label>
            <input type="password" name="password" required>
        </div>
        <button type="submit" class="btn btn-primary">Login as Member</button>
    </form>
</div>
{% endblock %}
""",

    "gym/home.html": """{% extends 'base.html' %}
{% block header %}Welcome to Gym Management System{% endblock %}
{% block content %}
<div style="text-align: center; margin-top: 50px;">
    <h2>Select Your Role to Login</h2>
    <br>
    <a href="{% url 'admin_login' %}" class="btn btn-primary" style="font-size: 20px; padding: 15px 30px; margin: 10px;">Admin Login</a>
    <a href="{% url 'member_login' %}" class="btn btn-success" style="font-size: 20px; padding: 15px 30px; margin: 10px;">Member Login</a>
</div>
{% endblock %}
""",

    "gym/admin_dashboard.html": """{% extends 'base.html' %}
{% block header %}Admin Dashboard{% endblock %}
{% block content %}
<div class="cards">
    <div class="card">
        <h3>Total Members</h3>
        <p>{{ total_members }}</p>
    </div>
    <div class="card">
        <h3>Active Memberships</h3>
        <p>{{ active_members }}</p>
    </div>
    <div class="card">
        <h3>Today's Registrations</h3>
        <p>{{ today_registrations }}</p>
    </div>
    <div class="card">
        <h3>Pending Payments</h3>
        <p>{{ pending_payments }}</p>
    </div>
</div>
{% endblock %}
""",

    "gym/member_list.html": """{% extends 'base.html' %}
{% block header %}Members{% endblock %}
{% block content %}
<div class="flex-between mb-20">
    <h2>All Members</h2>
    <a href="{% url 'member_create' %}" class="btn btn-primary">Add New Member</a>
</div>
<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Username</th>
            <th>Phone</th>
            <th>Plan</th>
            <th>Join Date</th>
            <th>Actions</th>
        </tr>
    </thead>
    <tbody>
        {% for m in members %}
        <tr>
            <td>{{ m.user.get_full_name }}</td>
            <td>{{ m.user.username }}</td>
            <td>{{ m.phone }}</td>
            <td>{{ m.plan.name|default:"None" }}</td>
            <td>{{ m.join_date }}</td>
            <td>
                <a href="{% url 'member_edit' m.pk %}" class="btn btn-warning">Edit</a>
                <a href="{% url 'member_delete' m.pk %}" class="btn btn-danger">Delete</a>
            </td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/member_form.html": """{% extends 'base.html' %}
{% block header %}{% if member %}Edit Member{% else %}Add Member{% endif %}{% endblock %}
{% block content %}
<div class="form-container">
    <form method="POST">
        {% csrf_token %}
        {% if not member %}
        <div class="form-group">
            <label>Username</label>
            <input type="text" name="username" required>
        </div>
        <div class="form-group">
            <label>Password</label>
            <input type="password" name="password" required>
        </div>
        {% endif %}
        <div class="form-group">
            <label>First Name</label>
            <input type="text" name="first_name" value="{{ member.user.first_name|default:'' }}" required>
        </div>
        <div class="form-group">
            <label>Last Name</label>
            <input type="text" name="last_name" value="{{ member.user.last_name|default:'' }}" required>
        </div>
        <div class="form-group">
            <label>Phone</label>
            <input type="text" name="phone" value="{{ member.phone|default:'' }}">
        </div>
        <div class="form-group">
            <label>Address</label>
            <input type="text" name="address" value="{{ member.address|default:'' }}">
        </div>
        <div class="form-group">
            <label>Membership Plan</label>
            <select name="plan">
                <option value="">None</option>
                {% for p in plans %}
                <option value="{{ p.id }}" {% if member.plan and member.plan.id == p.id %}selected{% endif %}>{{ p.name }} - ${{ p.price }}</option>
                {% endfor %}
            </select>
        </div>
        <button type="submit" class="btn btn-success">Save</button>
    </form>
</div>
{% endblock %}
""",

    "gym/plan_list.html": """{% extends 'base.html' %}
{% block header %}Membership Plans{% endblock %}
{% block content %}
<div class="flex-between mb-20">
    <h2>All Plans</h2>
    <a href="{% url 'plan_create' %}" class="btn btn-primary">Add New Plan</a>
</div>
<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Price</th>
            <th>Duration (Days)</th>
            <th>Actions</th>
        </tr>
    </thead>
    <tbody>
        {% for p in plans %}
        <tr>
            <td>{{ p.name }}</td>
            <td>${{ p.price }}</td>
            <td>{{ p.duration_days }}</td>
            <td>
                <a href="{% url 'plan_edit' p.pk %}" class="btn btn-warning">Edit</a>
                <a href="{% url 'plan_delete' p.pk %}" class="btn btn-danger">Delete</a>
            </td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/plan_form.html": """{% extends 'base.html' %}
{% block header %}{% if plan %}Edit Plan{% else %}Add Plan{% endif %}{% endblock %}
{% block content %}
<div class="form-container">
    <form method="POST">
        {% csrf_token %}
        <div class="form-group">
            <label>Name</label>
            <input type="text" name="name" value="{{ plan.name|default:'' }}" required>
        </div>
        <div class="form-group">
            <label>Price</label>
            <input type="number" step="0.01" name="price" value="{{ plan.price|default:'' }}" required>
        </div>
        <div class="form-group">
            <label>Duration (Days)</label>
            <input type="number" name="duration_days" value="{{ plan.duration_days|default:'' }}" required>
        </div>
        <button type="submit" class="btn btn-success">Save</button>
    </form>
</div>
{% endblock %}
""",

    "gym/confirm_delete.html": """{% extends 'base.html' %}
{% block header %}Confirm Delete{% endblock %}
{% block content %}
<div class="form-container">
    <h3>Are you sure you want to delete "{{ obj }}"?</h3>
    <form method="POST" style="margin-top: 20px;">
        {% csrf_token %}
        <button type="submit" class="btn btn-danger">Yes, Delete</button>
        <a href="javascript:history.back()" class="btn btn-primary">Cancel</a>
    </form>
</div>
{% endblock %}
""",

    "gym/payment_list.html": """{% extends 'base.html' %}
{% block header %}Payments{% endblock %}
{% block content %}
<table>
    <thead>
        <tr>
            <th>Member</th>
            <th>Amount</th>
            <th>Date</th>
            <th>Status</th>
            <th>Action</th>
        </tr>
    </thead>
    <tbody>
        {% for p in payments %}
        <tr>
            <td>{{ p.member.user.get_full_name|default:p.member.user.username }}</td>
            <td>${{ p.amount }}</td>
            <td>{{ p.date }}</td>
            <td>
                <span class="{% if p.status == 'Paid' %}text-success{% else %}text-danger{% endif %}">{{ p.status }}</span>
            </td>
            <td>
                <form method="POST" action="{% url 'admin_payment_status' p.pk %}">
                    {% csrf_token %}
                    <select name="status" onchange="this.form.submit()">
                        <option value="Pending" {% if p.status == 'Pending' %}selected{% endif %}>Pending</option>
                        <option value="Paid" {% if p.status == 'Paid' %}selected{% endif %}>Paid</option>
                    </select>
                </form>
            </td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/attendance_list.html": """{% extends 'base.html' %}
{% block header %}Attendance Records{% endblock %}
{% block content %}
<table>
    <thead>
        <tr>
            <th>Member</th>
            <th>Date</th>
            <th>Time In</th>
        </tr>
    </thead>
    <tbody>
        {% for a in records %}
        <tr>
            <td>{{ a.member.user.get_full_name|default:a.member.user.username }}</td>
            <td>{{ a.date }}</td>
            <td>{{ a.time_in }}</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/member_dashboard.html": """{% extends 'base.html' %}
{% block header %}Member Dashboard{% endblock %}
{% block content %}
<div class="cards">
    <div class="card">
        <h3>Current Plan</h3>
        <p>{{ member.plan.name|default:"No Plan Assigned" }}</p>
    </div>
    <div class="card">
        <h3>Join Date</h3>
        <p>{{ member.join_date }}</p>
    </div>
</div>

<h3>Recent Payments</h3>
<table class="mb-20">
    <thead><tr><th>Date</th><th>Amount</th><th>Status</th></tr></thead>
    <tbody>
        {% for p in payments %}
        <tr><td>{{ p.date }}</td><td>${{ p.amount }}</td><td>{{ p.status }}</td></tr>
        {% empty %}
        <tr><td colspan="3">No payments found.</td></tr>
        {% endfor %}
    </tbody>
</table>

<h3>Recent Attendance</h3>
<table>
    <thead><tr><th>Date</th><th>Time In</th></tr></thead>
    <tbody>
        {% for a in attendance %}
        <tr><td>{{ a.date }}</td><td>{{ a.time_in }}</td></tr>
        {% empty %}
        <tr><td colspan="2">No attendance records found.</td></tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/member_profile.html": """{% extends 'base.html' %}
{% block header %}My Profile{% endblock %}
{% block content %}
<div class="form-container">
    <form method="POST">
        {% csrf_token %}
        <div class="form-group">
            <label>Username (Read-only)</label>
            <input type="text" value="{{ member.user.username }}" disabled>
        </div>
        <div class="form-group">
            <label>First Name</label>
            <input type="text" name="first_name" value="{{ member.user.first_name }}" required>
        </div>
        <div class="form-group">
            <label>Last Name</label>
            <input type="text" name="last_name" value="{{ member.user.last_name }}" required>
        </div>
        <div class="form-group">
            <label>Phone</label>
            <input type="text" name="phone" value="{{ member.phone|default:'' }}">
        </div>
        <div class="form-group">
            <label>Address</label>
            <input type="text" name="address" value="{{ member.address|default:'' }}">
        </div>
        <button type="submit" class="btn btn-primary">Update Profile</button>
    </form>
</div>
{% endblock %}
""",

    "gym/member_payments.html": """{% extends 'base.html' %}
{% block header %}My Payments{% endblock %}
{% block content %}
<table>
    <thead>
        <tr>
            <th>Date</th>
            <th>Amount</th>
            <th>Status</th>
        </tr>
    </thead>
    <tbody>
        {% for p in payments %}
        <tr>
            <td>{{ p.date }}</td>
            <td>${{ p.amount }}</td>
            <td>{{ p.status }}</td>
        </tr>
        {% empty %}
        <tr><td colspan="3">No payments found.</td></tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
""",

    "gym/member_attendance.html": """{% extends 'base.html' %}
{% block header %}My Attendance{% endblock %}
{% block content %}
<table>
    <thead>
        <tr>
            <th>Date</th>
            <th>Time In</th>
        </tr>
    </thead>
    <tbody>
        {% for a in records %}
        <tr>
            <td>{{ a.date }}</td>
            <td>{{ a.time_in }}</td>
        </tr>
        {% empty %}
        <tr><td colspan="2">No attendance records found.</td></tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
"""
}

for path, content in templates.items():
    full_path = os.path.join(base_dir, 'templates', path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(content)

print("Templates created successfully.")
