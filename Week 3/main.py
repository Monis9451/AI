import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper
tinydict = {'name': 'john','code':6734, 'dept': 'sales'}
print (tinydict['name'])
# print (tinydict[2])
print (tinydict)
print (tinydict.keys())
print (tinydict.values())
# print (tinydict.values())
print (tinydict.items())
tinydict["monis"]="hussain"
print(tinydict)
print (tinydict.values())
if 'monis' in tinydict:
    print("Yes")