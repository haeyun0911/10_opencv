import pytesseract
import cv2
import matplotlib.pyplot as plt

#reader = easyocr.Reader(['ch_tra', 'en'],gpu = False)
img_path = '../img/chinese_tra.jpg'
#reader = easyocr.Reader(['ko'],gpu = False)
#img_path = '../img/12.png'
img = cv2.imread(img_path)

# 이미지 불러오기
#plt.figure(figsize = (8,8))
#plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
#plt.show()

# 텍스트 인식
#result = reader.readtext(img_path)
data = pytesseract.image_to_data(img_path,lang='chi_tra+eng', output_type=pytesseract.Output.DICT)
print(data)
#print(result)
'''
THRESHOLD = 0.5

for bbox, text, conf in data:
    if conf>= THRESHOLD:
        print(text)
        cv2.rectangle(img, pt1=bbox[0], pt2=bbox[2], color=(0,255,0), thickness=2)

    plt.figure(figsize=(8,8))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()
'''