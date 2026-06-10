#sozlar = ['assalom' , 'python' , 'uzun']
#print(list(map(len , sozlar)))
'''
sonlar = [1 , 2 , 3 , 54 , 5]
print(list(map(str , sonlar)))
'''
'''
sozlar = ['assalom' , 'python' , 'unli']
print(list(filter(lambda x: x[0] in 'aioue' , sozlar)))
'''
'''
sonlar = [5 , 45 , 56 , 99 , 100 , 555 , 600 , 900 , 999]
print(list(filter(lambda x: 100 <= x <= 999 , sonlar)))
'''
'''
ismlar = ['diyorbek' , 'ali' , 'davron']
print(list(map(lambda x: 'Mr' + x , ismlar)))
'''
sonlar = [5 , 22 , 56 , 87 , 95]
fuft_sonlar = filter(lambda x: x % 2 == 0 , sonlar)
kopaytuvchilar = list(map(lambda x: x*10 , fuft_sonlar))
print(kopaytuvchilar)

