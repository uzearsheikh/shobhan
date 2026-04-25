#!/bin/bash
# ================================================
# SHOBHAN — Setup & Run Script
# ================================================
echo ""
echo "  ╔══════════════════════════════════╗"
echo "  ║     SHOBHAN — Fashion Platform   ║"
echo "  ╚══════════════════════════════════╝"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip install Django==4.2.7 Pillow==10.1.0 --quiet

# Run migrations
echo "🗄️  Setting up database..."
python manage.py makemigrations accounts --settings=shobhan_project.settings 2>/dev/null
python manage.py makemigrations orders products creators credits --settings=shobhan_project.settings 2>/dev/null
python manage.py migrate --settings=shobhan_project.settings

# Create superuser (admin)
echo ""
echo "👤 Creating default admin user..."
python manage.py shell --settings=shobhan_project.settings << 'PYEOF'
from apps.accounts.models import User
if not User.objects.filter(username='admin').exists():
    u = User.objects.create_superuser('admin', 'admin@shobhan.com', 'admin123')
    u.role = 'admin'
    u.save()
    print("  ✓ Admin created: username=admin, password=admin123")
else:
    print("  ✓ Admin already exists")

if not User.objects.filter(username='customer1').exists():
    u = User.objects.create_user('customer1', 'customer@shobhan.com', 'pass123')
    u.role = 'customer'
    u.credits = 100
    u.save()
    print("  ✓ Customer created: username=customer1, password=pass123")

if not User.objects.filter(username='creator1').exists():
    u = User.objects.create_user('creator1', 'creator@shobhan.com', 'pass123')
    u.role = 'creator'
    u.save()
    from apps.creators.models import CreatorProfile
    CreatorProfile.objects.create(user=u, bio='Passionate upcycler', specialization='Hand embroidery', is_approved=True)
    print("  ✓ Creator created: username=creator1, password=pass123")
PYEOF

echo ""
echo "✅ Setup complete!"
echo ""
echo "  🌸 Shobhan is ready at: http://127.0.0.1:8000"
echo ""
echo "  Test Accounts:"
echo "  ┌─────────────────────────────────────────┐"
echo "  │ Admin    → admin / admin123             │"
echo "  │ Customer → customer1 / pass123          │"
echo "  │ Creator  → creator1 / pass123           │"
echo "  └─────────────────────────────────────────┘"
echo ""
echo "  💳 Razorpay: Add your keys in shobhan_project/settings.py"
echo ""

# Start server
python manage.py runserver --settings=shobhan_project.settings
