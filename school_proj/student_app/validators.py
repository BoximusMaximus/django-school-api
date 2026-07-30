from django.core.exceptions import ValidationError
import re

def validate_name_format(value:str):
    is_valid = re.fullmatch(r'^[A-Z][a-z]* [A-Z].? [A-Z][a-z]*$', value)
    if not is_valid:
        raise ValidationError(
            message='Name must be in the format "First Middle Initial. Last"',
            params= {"value" : value }
        )

def validate_email_format(value:str):
    is_valid = re.fullmatch(r'[a-zA-z]*@school.com$', value)
    if not is_valid:
        raise ValidationError(
            message='Invalid school email format. Please use an email ending with "@school.com".',
            params= {"value": value }
        )
def validate_locker_num_format(value:str):
    is_valid = re.fullmatch(r'[^a-zA-z]{2}-[^a-zA-z]{2}-[^a-zA-z]{2}', value)
    if not is_valid:
        raise ValidationError(
            message='Combination must be in the format "12-12-12"',
            params= {"value": value }
        )