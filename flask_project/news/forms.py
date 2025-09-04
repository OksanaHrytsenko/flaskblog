from wtforms import Form, StringField, TextAreaField, SelectField, FileField
from wtforms import PasswordField, validators


class PostForm(Form):
    title = StringField('Заголовок статьм')
    content = TextAreaField('Текст статьи:', render_kw={'rows': 15})
    category = SelectField('Категория:', choices=[])
    picture = FileField('Картинка для статьи')


class Registration(Form):
    username = StringField('логин *', [validators.DataRequired()])
    first_name = StringField('Имя *', [validators.DataRequired()])
    last_name = StringField('Фамилия *', [validators.DataRequired()])
    phone = StringField('Контактный номер')
    email = StringField('Почта *', [validators.DataRequired()])
    password = PasswordField('Пароль *', [validators.length(min=1, max=15),
                                          validators.EqualTo('confirm',
                                                             message='Пароль должен совпадать')])
    confirm = PasswordField('Потверждения пароля *', [validators.DataRequired()])


class UserLogin(Form):
    username = StringField('Логин')
    password = PasswordField('Пароль')


class UpdateUserProfile(Form):
    username = StringField('логин *', [validators.DataRequired()])
    first_name = StringField('Имя *', [validators.DataRequired()])
    last_name = StringField('Фамилия *', [validators.DataRequired()])
    phone = StringField('Контактный номер ')
    email = StringField('Почта *', [validators.DataRequired()])
    bio = TextAreaField('БИО:', render_kw={'rows': 5})
    photo = FileField('Аватарка')
