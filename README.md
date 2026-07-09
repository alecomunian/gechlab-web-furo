# gechlab-web-furo

The web site of the GECH lab, a static web site created with Sphinx
with the "furo" theme.

## Set up

To modify this web-page, the main steps are:

1. Edit the `rst` files according to your needs.
2. Run `make html` in the main folder. In some cases, if important
   changes are made, it can be useful to run also `make clean` before
   `make html`, to clean up some changes files that are not automatically
   updated.
3. Check off-like if you like the result: simply open with a web browser
   the file `_build/index.html`.
4. If the compilation was OK, you can then upload all the content of the
   folder `_build/` into the repository provided by the IT service of the
   University.



## Requirements

To compile the `rst` file you will need a Python development
environment with a number of libraries, including for example *sphinx*
and the theme *furo*.
