
inv = {
    'nvidia' : {
        '5090' : {
            'normal' : {
                'asus' : 10 ,
                'msi' : 21 ,
                'gigabyte' : 13 
            } ,
            'oc' : {
                'asus' : 8 ,
                'msi' : 4 ,
                'gigabyte' : 7
            }
            } , 
        '5080' : {
            'normal' : {
                'asus' : 3 ,
                'msi' : 6 ,
                'gigabyte' : 8
            } ,
            'oc' : {
                'asus' : 7 ,
                'msi' : 14 ,
                'gigabyte' : 17
            }
            } ,
        '5070' : {
            'normal' : {
                'asus' : 32 ,
                'msi' : 13 ,
                'gigabyte' : 10
            } ,
            'ti' : {
                'asus' : 13 ,
                'msi' : 11 ,
                'gigabyte' : 15
            } ,
            'oc' : {
                'asus' : 17 ,
                'msi' : 23 ,
                'gigabyte' : 14
            }
            }
    } ,
    'amd' : {
        '9070' : {
            'normal' : {
                'asus' : 13 ,
                'sapphire' : 10 ,
                'xfx' : 4
            } ,
            'xt' : {
                'asus' : 12 ,
                'sapphire' : 19 ,
                'xfx' : 15
            }
            } ,
        '9060' : {
            'normal' : {
                'asus' : 2 ,
                'sapphire' : 5 ,
                'xfx' : 4
            } ,
            'xt' : {
                'asus' : 4 ,
                'sapphire' : 8 ,
                'xfx' : 3
            }
            } ,
        '6900' : {
            'normal' : {
                'asus' : 18 ,
                'sapphire' : 26 ,
                'xfx' : 43
            } ,
            'xt' : {
                'asus' : 14 ,
                'sapphire' : 34 ,
                'xfx' : 56
            }
            }
    }
}
 
for brand , models in inv.items() :
    print('\n',brand)
    for model , version in models.items() :
        for zmodel , tedad in version.items() :
            print(model, zmodel, tedad)
    
inv['amd']['9060']['xt']['sapphire'] = 9
print('\n')
print(inv['amd']['9060']['xt']['sapphire'])


del inv['nvidia']['5080']['normal']['asus']


inv['amd']['6900']['normal']['zotac'] = 3


brand = input('brand = ').lower()
model = input('model = ').lower()
zmodel = input('under model = ').lower()
mark = input('mark = ').lower()
    
if brand in inv :
    if model in inv[brand] :
        if zmodel in inv[brand][model] :
            if mark in inv[brand][model][zmodel] :
                print('mojood !!!') , print('tedad = ', inv[brand][model][zmodel][mark])
            else :
                print('mark does not exist !')
        else :
            print('under model does not exist !')
    else : 
        print ('model does not exist !')
else :
    print ('brand does not exist')              