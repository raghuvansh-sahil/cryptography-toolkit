import hashlib

def hashText(text):
    hash = hashlib.sha256(text.encode())
    return hash.hexdigest()

def hashFile(filePath):
    hash = hashlib.new('sha256')
    with open(filePath, 'rb') as file:
        while True:
            chunk = file.read(1024)
            if chunk == b'':
                break
            hash.update(chunk)
    return hash.hexdigest()

def verifyIntegrity(file1, file2):
    hash1 = hashFile(file1)
    hash2 = hashFile(file2)
    print(f'Checking integrity between {file1} and {file2}')
    if hash1 == hash2:
        return 'File is intact. No modifications have been made.'
    return 'File has been modified. Possibly unsafe.'

if __name__ == '__main__':
    print(f'SHA Hash of File is: {hashFile('files/sample.txt')}')
    print(verifyIntegrity('files/sample.txt', 'files/intact_sample.txt'))
    print(verifyIntegrity('files/sample.txt', 'files/modified_sample.txt'))