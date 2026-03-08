from padislib._api import padisapi
from padislib.api.decorators import (
    group,
    group_description,
    hints,
    title,
    score,
)

parteA = """```
git commit -a -m"1"
git branch featureA
git checkout featureA
git commit -a -m"2"
git checkout main
git commit -a -m"3"
git checkout featureA
git commit -a -m"4"
git checkout main
git merge featureA
```"""

parteB1 = """Nuevas features de ToDoApp

- uncomplete
- addTimer"""

parteB2 = r"""const uncompleteTask = \(name\) => {
( |\n)*const task = tasks\.find\((\(|)task(\)|) => task\.name === name\);
( |\n)*task\.done = false;
}"""
parteB3 = r"""const addTimer = \(name, time\) => {
( |\n)*const task = tasks\.find\((\(|)task(\)|) => task\.name === name\);
( |\n)*task\.timer = time;
}"""


api = padisapi()


@title(api, "Checkeo del nombre del estudiante")
@hints(api, [["Recuerde escribir su nombre en el archivo README.md.", 1]])
@score(api, 1)
def check_name():
    api.plain_text_checks.check_file_content(
        "README.md",
        r"- Nombre: (?!XXXXXXXX)([A-Za-zÁÉÍÓÚáéíóúÑñ]+(?: [A-Za-zÁÉÍÓÚáéíóúÑñ]+)*)",
    )


@title(api, "Checkeo del número de estudiante")
@hints(
    api,
    [["Recuerde escribir su número de estudiante en el archivo README.md.", 2]],
)
@score(api, 1)
def check_student_number():
    api.plain_text_checks.check_file_content(
        "README.md", r"mero de estudiante: (?!XXXXXXXX)(\d{6})"
    )


@group(api, "Parte A")
@group_description(api, "Verifica la existencia de un issue 'Parte A'")
@title(api, "Existe issue 'Parte A'")
@score(api, 1)
def check_part_a():
    api.version_control_checks.check_issue_exists("Parte A", parteA)


@group(api, "Parte B")
@group_description(api, "Verifica la documentación de cambios")
@title(api, "Documentación de cambios")
@score(api, 1)
@hints(api,
    [
        ["Recuerde agregar el título a la lista.", 3],
        ["Recuerde utilizar el carácter lista del formato markdown.", 4]
    ]
)
def check_part_b1():
    api.version_control_checks.verify_file_content_in_branch(
        "main", "doc/informe.md", parteB1
    )


@group(api, "Parte B")
@title(
    api,
    "A partir de 'main' crear una nueva rama 'uncomplete' y moverse a dicha rama para agregar la feature",
)
@score(api, 1)
def check_part_b2_a():
    api.version_control_checks.verify_branch_parent("uncomplete", "main")


@group(api, "Parte B")
@title(api, "Feature 'uncomplete'")
@score(api, 1)
def check_part_b2_b():
    api.version_control_checks.verify_file_content_in_branch(
        "uncomplete", "src/todoapp.js", parteB2
    )


@group(api, "Parte B")
@title(
    api,
    "A partir de 'main' crear una nueva rama 'addTimer' y moverse a dicha rama para agregar la feature",
)
@score(api, 1)
def check_part_b3_a():
    api.version_control_checks.verify_branch_parent("addTimer", "main")


@group(api, "Parte B")
@title(api, "Feature 'addTimer'")
@score(api, 1)
def check_part_b3_b():
    api.version_control_checks.verify_file_content_in_branch(
        "addTimer", "src/todoapp.js", parteB3
    )


@group(api, "Parte B")
@title(api, "Merge de features uncomplete")
@score(api, 1)
def check_part_b4_a():
    api.version_control_checks.is_branch_merged("uncomplete", "main")


@group(api, "Parte B")
@title(api, "Merge de features addTimer")
@score(api, 1)
def check_part_b4_b():
    api.version_control_checks.is_branch_merged("addTimer", "main")


api.end()