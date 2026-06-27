#what happens internally when python executes an import module_name statement?

''' 1 Search for the module  in current directory,standard library or installed package
 2 Loads the module into memory if is found
 3 Executes all top-level statements in module
 4 creates a module object and adds it to program's namespace
 5 Caches the module in sys.modules so it it is imported again,python reuses the loaded
   module instead of executing it again'''