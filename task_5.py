'''Q5. Create a Login System: (4 Marks)
• Private variable __password = 'python@123'
• Private variable __attempts = 3
• Method login(password):
® Wrong password: attempts -= 1, show remaining
® If attempts == 0: raise AccountLockedError
® Correct: print 'Login successful!'
• Handle AccountLockedError with finally block.'''

class Login_system:
    def password(self):
        __password = 'python@123'
        __attempts = 3

    def login(self,password):
        