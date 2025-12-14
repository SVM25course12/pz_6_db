# samplesite/routers.py
class AuthRouter:
    """
    Роутер для управления несколькими базами данных.
    Все модели из приложений auth, contenttypes, sessions, admin используют auth_db
    Все остальные модели используют default
    """
    
    route_app_labels = {'auth', 'contenttypes', 'sessions', 'admin'}

    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return 'auth_db'
        return 'default'

    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return 'auth_db'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        """
        Разрешаем отношения между объектами, если оба находятся в одной базе данных
        """
        db_set = {'auth_db', 'default'}
        if obj1._state.db in db_set and obj2._state.db in db_set:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Указываем, в какую БД применять миграции
        """
        if app_label in self.route_app_labels:
            return db == 'auth_db'
        return db == 'default'
