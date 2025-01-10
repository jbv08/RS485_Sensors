#!/usr/bin/env python3
def combined_hex(a,b):
        comb1 = format(a,'x')
        comb2= format(b,'x')
        combined = comb1+comb2
        combined_hex = int(combined,16)
        combined_out = combined_hex/1000
        #print(combined_hex)
        #print (type(comb1))
        #function.append_hex(comb2,comb1)
        #print(combined)
        #print (comb2)
        #print(comb1)
        return (combined_out)