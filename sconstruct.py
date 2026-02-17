from misc.sconshint import *
from misc.filehandling import *
import os

obj_path = 'build/obj'
this_path = os.getcwd() # Also Acts as the name for the Application
file_types = ['.cpp', '.h', '.hpp', '.c']
files = []
paths = []
libraries = []
# libraries = ['GL', 'GLU', 'glut', 'glfw'] # OpenGL Libraries

env = Environment()

env.SConsignFile('build/db/.sconsign.dblite') # Moves the DBLite File

# paths += get_all_sub_dirs('external')
paths += get_all_sub_dirs('src')

# creates a alias directory, where <src_dir> is replaced by <variant_dir>
env.VariantDir(obj_path, 'src', duplicate=0)

print('Using directories:')
print(paths)

files += get_all_files(paths, file_types)

print('Adding Files:')
for f in files:
	print(f)

env.Program('build/out/%s' % os.path.basename(this_path), files, LIBS=libraries)