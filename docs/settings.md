## Settings

`JQUERY_URL`
:   Defaults to `True`, which loads jQuery 2.2.0 from Google's CDN. Put a full URL here to
    load a different version, or set `JQUERY_URL = False` to disable loading jQuery
    altogether. A falsy value other than `False` (for example `None` or `""`) loads the
    jQuery files bundled with `smart_selects` unless `USE_DJANGO_JQUERY = True`.

`USE_DJANGO_JQUERY`
:   Set to `True` to load jQuery from Django's admin static files. This is used when
    `JQUERY_URL` is `True` (the default) or another falsy value; an explicit URL in
    `JQUERY_URL` still takes precedence. Set `JQUERY_URL = False` to disable loading
    jQuery altogether.
