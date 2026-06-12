'''Q4. Create class AgeVerification: (4 Marks)
• Method set_age(age):
® If age < 0 : raise ValueError
® If age < 18 : raise custom UnderAgeError
® If age > 100 : raise custom InvalidAgeError
® Else : print 'Valid age!'
• Handle all exceptions with finally block.'''

class AgeVerification:
    def Set_age(self,age):
        