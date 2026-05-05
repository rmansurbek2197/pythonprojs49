class LoginAttemptLimiter:
    def __init__(self, max_attempts=3, timeout=60):
        self.max_attempts = max_attempts
        self.timeout = timeout
        self.attempts = {}

    def is_allowed(self, username):
        if username not in self.attempts:
            self.attempts[username] = {'attempts': 0, 'last_attempt': 0}
        if self.attempts[username]['attempts'] >= self.max_attempts:
            if time.time() - self.attempts[username]['last_attempt'] < self.timeout:
                return False
            else:
                self.attempts[username]['attempts'] = 0
        return True

    def login_attempt(self, username, password):
        if not self.is_allowed(username):
            return False
        if not self.check_credentials(username, password):
            self.attempts[username]['attempts'] += 1
            self.attempts[username]['last_attempt'] = time.time()
            return False
        return True

    def check_credentials(self, username, password):
        return username == 'admin' and password == 'password'

import time
import hashlib

class LoginSystem:
    def __init__(self):
        self.limiter = LoginAttemptLimiter()
        self.users = {}

    def register(self, username, password):
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        self.users[username] = hashed_password

    def login(self, username, password):
        if not self.limiter.login_attempt(username, password):
            return False
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        if username in self.users and self.users[username] == hashed_password:
            return True
        return False

def main():
    system = LoginSystem()
    system.register('admin', 'password')
    for _ in range(5):
        print(system.login('admin', 'wrongpassword'))
    print(system.login('admin', 'password'))

if __name__ == '__main__':
    main()