# Hudba

Webová aplikace v Djangu pro evidenci hudebníků a jejich písní.

## Spuštění

```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Aplikace pak běží na http://127.0.0.1:8000/

Pro administraci vytvořte účet:

```
python manage.py createsuperuser
```

Administrace je na http://127.0.0.1:8000/admin/
