from nltk.corpus import stopwords
from nltk.probability import FreqDist
import nltk
import pymorphy3
import string
from pathlib import Path

cwd = Path.cwd()
target_dir = cwd / 'utf8'
m = []


nltk.download('stopwords')
morph = pymorphy3.MorphAnalyzer()

def clear_text():
    for file1 in target_dir.iterdir():
        file = open(r'file1', encoding='utf-8')

        copy_file = [x for x in file]  # создаём копию файла в виде переменной


        marks = '''!""“”()[]{};?@#$%:'"\,./^&;*_«»—+.:<=>`-|~'''

        w = []
        for i in copy_file:
            for x in i:
                if x in (marks or string.digits):
                    i = i.replace(x, " ")  # убираем знаки препинания и цифры
            w.append(i.lower())  # понижаем регистр

        w = [line.rstrip() for line in w]  # не ебу зачем эта строчка, Даша писала @Денис

        b = []
        for i in w:
            if i != '':
                b += i.split()  # удаление переносов строк и токенизация
        w.clear()  # чистим список, чтобы использовать его в дальнейшем
        print(b)

        for i in b:
            w += [morph.parse(i)[0].normal_form]
        print(w)
        length = len(w)
        stop_words = stopwords.words('russian')
        stop_words1 = ['это', 'несмотря', 'всё', 'кажется', 'такое', 'свои', 'также', 'каким', 'этим', 'коем', 'лишь', 'своем', 'своих', 'либо', 'каких', 'которой', 'таки', 'чему', 'нам', 'наши', 'нами', 'итак', 'те', 'кое', 'нашего', 'который', 'мой', "наш", 'часто', 'ля', "мочь", 'однако']
        all_stopwords = stop_words + stop_words1
        for i in all_stopwords:
            for j in w:
                if j == i:
                    w.remove(i)

        print(w)

        fdist = dict(FreqDist(w))

        #print(balls, "\n", execution_time)
        print(fdist)
        for key in sorted(fdist, key=fdist.get, reverse=True):
            print(key.upper(), fdist[key], sep='\t')

        frequency = []
        for l in fdist:
            frequency.append(fdist[l]/length)
        print(frequency)
    return frequency
print(clear_text())
