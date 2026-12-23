# Bash Wrapped
A simple Python program to know your most used commands based on your history.

## Usage
```
$ ./bash_wrapped.py  # Basic usage, compatible with most shells
$ ./bash_wrapped.py p=/path/to/file  # Default: $HISTFILE. Custom history file
$ ./bash_wrapped.py m=a  # Default: 's'. 'a' considers entire commands,
$			# while 's' only considers the first word
$ ./bash_wrapped.py r=True  # Default: 'False'. Shows the least ranked items
$ ./bash_wrapped.py n=500  # Default: 20. Number of rows to show
$ ./bash_wrapped.py f=substring  # Default: "". Filters out commands that don't
$				# contain the substring
```
Combining arguments is allowed.

Have fun!
