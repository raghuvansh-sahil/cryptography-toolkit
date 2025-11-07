from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def checkStrength(password):
    result = zxcvbn(password)
    score = result['score']
    if score == 4: 
        response = f'Very strong password: Score of {score}'
    elif score == 3:
        response = f'Strong enough password: Score of {score}'
    else:
        feedback = result.get('feedback')
        warning = feedback.get('warning')
        suggestions = feedback.get('suggestions')
        response = f'Weak password: Score of {score}'
        response += f'\nWarning: {warning}'
        response += f'\nSuggestions: '
        for suggestion in suggestions:
            response += f' {suggestion}'
    return response    

def hashPassword(password):
    salt = bcrypt.gensalt()
    hashedPassword = bcrypt.hashpw(password.encode(), salt)
    return hashedPassword

def verifyPassword(password, hashedPassword):
    if bcrypt.checkpw(password.encode(), hashedPassword):
        return 'Password is correct. Access granted!'
    else:
        return 'Incorrect password. Access denied.'

if __name__ == '__main__':
    while True:
        password = getpass('Enter a password to check strength: ')
        print(checkStrength(password))
        if checkStrength(password).startswith('Weak'):
            print('Please choose a stronger password.')
        else: 
            break
    hashedPassword = hashPassword(password)
    print(f'Hashed password: {hashedPassword}')
    attempt = getpass('Re-enter the password to verify: ')
    print(verifyPassword(attempt, hashedPassword))