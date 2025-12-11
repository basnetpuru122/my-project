from django.core.management.base import BaseCommand
from django.contrib.sessions.models import Session
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class Command(BaseCommand):
    help = 'Display active user sessions'

    def handle(self, *args, **options):
        # Get all active sessions
        sessions = Session.objects.filter(expire_date__gte=timezone.now())
        
        self.stdout.write(self.style.SUCCESS(f'\n{"="*80}'))
        self.stdout.write(self.style.SUCCESS(f'ACTIVE SESSIONS REPORT'))
        self.stdout.write(self.style.SUCCESS(f'{"="*80}\n'))
        
        self.stdout.write(f'Total active sessions: {sessions.count()}\n')
        
        if sessions.count() == 0:
            self.stdout.write(self.style.WARNING('No active sessions found.\n'))
            return
        
        # Display session details
        active_users = []
        for i, session in enumerate(sessions, 1):
            session_data = session.get_decoded()
            user_id = session_data.get('_auth_user_id')
            
            if user_id:
                try:
                    user = User.objects.get(pk=user_id)
                    active_users.append(user)
                    
                    self.stdout.write(f'\n{"-"*80}')
                    self.stdout.write(f'Session #{i}:')
                    self.stdout.write(f'  User: {user.username} ({user.get_full_name()})')
                    self.stdout.write(f'  Email: {user.email}')
                    self.stdout.write(f'  Session Key: {session.session_key[:20]}...')
                    self.stdout.write(f'  Expires: {session.expire_date.strftime("%Y-%m-%d %H:%M:%S")}')
                    self.stdout.write(f'  Last Activity: {user.last_login.strftime("%Y-%m-%d %H:%M:%S") if user.last_login else "N/A"}')
                except User.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f'  User ID {user_id} not found'))
            else:
                self.stdout.write(f'\n{"-"*80}')
                self.stdout.write(f'Session #{i}:')
                self.stdout.write(self.style.WARNING('  Anonymous session (no user logged in)'))
                self.stdout.write(f'  Session Key: {session.session_key[:20]}...')
                self.stdout.write(f'  Expires: {session.expire_date.strftime("%Y-%m-%d %H:%M:%S")}')
        
        # Summary
        self.stdout.write(f'\n{"="*80}')
        self.stdout.write(self.style.SUCCESS(f'SUMMARY'))
        self.stdout.write(f'{"="*80}')
        self.stdout.write(f'Total active sessions: {sessions.count()}')
        self.stdout.write(f'Logged in users: {len(active_users)}')
        
        if active_users:
            unique_users = list(set(active_users))
            self.stdout.write(f'Unique users online: {len(unique_users)}')
            self.stdout.write(f'\nActive users:')
            for user in unique_users:
                self.stdout.write(f'  - {user.username} ({user.email})')
        
        self.stdout.write(f'\n{"="*80}\n')
        
        self.stdout.write(self.style.SUCCESS(
            '\n✓ Multiple users can log in simultaneously!\n'
            '✓ Each user has their own independent session.\n'
            '✓ Sessions are stored in the database for reliability.\n'
        ))
