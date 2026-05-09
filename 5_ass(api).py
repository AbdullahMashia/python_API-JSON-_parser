import urllib.request, urllib.parse
import ssl , json

def prin_all(ob):

    tp = type(ob)


    for a in ob:

        if tp is  list:
            if type(a) is list:
                prin_all(a)

            elif type(a) is dict:


                prin_all(a)

        elif tp is dict:
            if type(ob[a]) is list:
                prin_all(ob[a])

            elif type(ob[a]) is dict:


                prin_all(ob[a])
            if a =="plus_code":
                print(ob[a])



        else :
            print("header===>",a)
            break
location = input("Enter the location:").strip()

url = 'http://py4e-data.dr-chuck.net/opengeo?'
param = dict()

param['q'] = location

url = url+ urllib.parse.urlencode(param)

req = json.loads(urllib.request.urlopen(url).read().decode())

prin_all(req)
