# Generated manually for Dunguza - Ethiopia's Premier Online Marketplace

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0007_alter_cart_user'),
    ]

    operations = [
        # Remove Razorpay fields
        migrations.RemoveField(
            model_name='cart',
            name='razorpay_order_id',
        ),
        migrations.RemoveField(
            model_name='cart',
            name='razorpay_payment_id',
        ),
        migrations.RemoveField(
            model_name='cart',
            name='razorpay_payment_signature',
        ),
        
        # Add Chapa fields
        migrations.AddField(
            model_name='cart',
            name='chapa_tx_ref',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name='cart',
            name='chapa_payment_id',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name='cart',
            name='chapa_payment_status',
            field=models.CharField(blank=True, max_length=50, null=True),
        ),
    ]