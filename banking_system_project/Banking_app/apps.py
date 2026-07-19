from django.apps import AppConfig


class BankingAppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    
    name = 'Banking_app'

    def ready(self):
        import Banking_app.signals  # noqa: F401
