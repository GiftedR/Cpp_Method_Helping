from SCons.Script import *
from misc.sconshint import *
import os

def get_all_sub_dirs(startingdir:str) -> list:
	return [x[0] for x in os.walk(startingdir)]

def get_all_files(paths:list[str], file_types:list[str], obj_path:str = 'build/obj') -> list:
	local_files = []
	for dir in paths:
		for ext in file_types:
			path = '%s/%s/*%s' % (obj_path, dir, ext)
			if '%s/src' % obj_path in path:
				path = path.replace('src/', '')
				print(path)
			local_files += Glob(path)
	
	return local_files