"""
Q1 – Are Django signals synchronous or asynchronous?

PROOF: The post_save handler sleeps for 2 seconds.
If signals were async, save() would return instantly (~0 s).
If signals are sync, save() blocks until the handler finishes (~2 s).

Result: elapsed ≈ 2 s  →  signals are SYNCHRONOUS.
"""
import time
from django.core.management.base import BaseCommand
from signals_demo.models import MyModel
import signals_demo.signals as sig


class Command(BaseCommand):
    help = "Q1: Prove Django signals execute synchronously"

    def handle(self, *args, **options):
        self.stdout.write("\n=== Q1: Synchronous vs Asynchronous ===\n")
        sig.Q1_log.clear()
        sig.ACTIVE_QUESTION = "Q1"

        start = time.time()
        self.stdout.write("Calling MyModel.save() …")
        obj = MyModel(name="q1_test")
        obj.save()                        # blocks until 2-s handler returns

        elapsed = time.time() - start
        sig.ACTIVE_QUESTION = None

        self.stdout.write(f"\nsave() returned after {elapsed:.2f}s")
        self.stdout.write(f"Handler log: {sig.Q1_log}\n")

        if elapsed >= 2:
            self.stdout.write(self.style.SUCCESS(
                "✔  CONCLUSION: Signals are SYNCHRONOUS.\n"
                "   save() did NOT return until the 2-second handler finished.\n"
            ))
        else:
            self.stdout.write(self.style.ERROR("✘ elapsed < 2 s – check handler."))
