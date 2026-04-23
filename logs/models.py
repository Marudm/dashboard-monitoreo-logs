from django.db import models

class Server(models.Model):
    ENVIRONMENT_CHOICES = [
        ('development', 'Development'),
        ('staging', 'Staging'),
        ('production', 'Production'),
    ]
    name        = models.CharField(max_length=100)
    ip_address  = models.CharField(max_length=45)
    environment = models.CharField(max_length=11, choices=ENVIRONMENT_CHOICES, default='production')
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'servers'

    def __str__(self):
        return f"{self.name} ({self.ip_address})"


class Log(models.Model):
    LEVEL_CHOICES = [
        ('DEBUG',    'Debug'),
        ('INFO',     'Info'),
        ('WARNING',  'Warning'),
        ('ERROR',    'Error'),
        ('CRITICAL', 'Critical'),
    ]
    server     = models.ForeignKey(Server, on_delete=models.CASCADE, related_name='logs')
    level      = models.CharField(max_length=8, choices=LEVEL_CHOICES)
    message    = models.CharField(max_length=1000)
    source     = models.CharField(max_length=255, blank=True, null=True)
    metadata   = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'logs'

    def __str__(self):
        return f"[{self.level}] {self.message[:50]}"


class Alert(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('sent',     'Sent'),
        ('failed',   'Failed'),
        ('resolved', 'Resolved'),
    ]
    CHANNEL_CHOICES = [
        ('email',   'Email'),
        ('webhook', 'Webhook'),
        ('slack',   'Slack'),
    ]
    log          = models.ForeignKey(Log, on_delete=models.CASCADE, related_name='alerts')
    status       = models.CharField(max_length=8, choices=STATUS_CHOICES, default='pending')
    channel      = models.CharField(max_length=7, choices=CHANNEL_CHOICES)
    message_sent = models.TextField(blank=True, null=True)
    triggered_at = models.DateTimeField(auto_now_add=True)
    resolved_at  = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'alerts'

    def __str__(self):
        return f"Alert [{self.status}] via {self.channel}"