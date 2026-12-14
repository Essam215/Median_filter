def rle_encode (data) :
    encoding = ''   
    prev_char = ''
    count = 1
    
    if not data:
        return ''
    
    for char in data:
        if char != prev_char:
            if prev_char:
                encoding += str(count) + prev_char
            count = 1
            prev_char = char
        else:
            count += 1
    encoding += str(count) + prev_char
    return encoding



string = input()

print(rle_encode(string))



def rle_decode(data):
    original_text = ''
    
    for i in range(0, len(data) - 1):
        if i % 2 != 0:
            continue
        for j in range(int(data[i])):
            original_text += data[i + 1]
    return original_text



def rle_simple_decode(data):
    decoded = ''
    count = ''
    
    for char in data:
        if char.isdigit():
            count += char
        else:
            decoded += char * int(count)
            count = ''
            
    return decoded