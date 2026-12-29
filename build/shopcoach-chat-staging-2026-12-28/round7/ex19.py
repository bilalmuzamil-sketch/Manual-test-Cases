from draw import *
from PIL import Image
import json
shot('V1',(868,325,2560,1985),'"Fix all" became three diagnoses, with no parts (S2-77473)','A torn-off mudflap has nothing to diagnose.',[('m',1)],[('a',2,{'badge_side':'right'}),('b',3,{'badge_side':'right'}),('c',4,{'badge_side':'right'})],['1: the advisor lists three faults and says "Fix all".','2, 3, 4: each one is only diagnosed. Parts (0) on every line.'],'fixall.png','rv/v')
