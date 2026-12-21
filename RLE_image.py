import cv2

def rle_image(data):
    encoding = ''
    prev_pixel = ''
    count = 1
    
    if len(data) == 0:
        return ''

    for pixel in data:
        if pixel != prev_pixel:
            if prev_pixel != '':
                encoding += str(count) + '(' + str(prev_pixel)+ ')'
                count = 1
            prev_pixel = pixel
        else:
            count += 1
    
    encoding += str(count) + '(' + str(prev_pixel)+ ')'
    return encoding


image = cv2.imread("images.jfif", cv2.IMREAD_GRAYSCALE)

data = image.flatten()

print(rle_image(data=data))