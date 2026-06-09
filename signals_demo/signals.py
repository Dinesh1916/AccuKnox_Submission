import time
import threading
from django.db import connection
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MyModel

# ─────────────────────────────────────────────────────────────
# Shared control flags – each command activates only its own handler
# ─────────────────────────────────────────────────────────────
ACTIVE_QUESTION = None   # set to "Q1", "Q2", or "Q3" before save()

Q1_log = []
Q2_log = {}
Q3_log = {}


@receiver(post_save, sender=MyModel, dispatch_uid="central_handler")
def central_handler(sender, instance, **kwargs):
    global ACTIVE_QUESTION

    if ACTIVE_QUESTION == "Q1":
        print("  [Q1 handler] START – sleeping 2 seconds...")
        time.sleep(2)
        print("  [Q1 handler] END")
        Q1_log.append("handler_ran")

    elif ACTIVE_QUESTION == "Q2":
        Q2_log["handler_thread"] = threading.get_ident()
        print(f"  [Q2 handler] thread id = {threading.get_ident()}")

    elif ACTIVE_QUESTION == "Q3":
        count_inside = MyModel.objects.filter(pk=instance.pk).count()
        Q3_log["count_inside_handler"] = count_inside
        print(f"  [Q3 handler] rows visible inside handler (same txn): {count_inside}")
        connection.set_rollback(True)
        Q3_log["rolled_back"] = True
        print("  [Q3 handler] transaction marked for rollback")
