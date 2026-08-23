from jinja2 import Environment, FileSystemLoader
import yaml
import os

file_dir = os.path.dirname(os.path.abspath(f"{__file__}/../"))
env = Environment(loader=FileSystemLoader(file_dir))
template = env.get_template('templates/dag_template_ml.jinja2')

for filename in os.listdir(f"{file_dir}/inputs"):
    print(filename)
    if filename.endswith('.yaml'):
        with open(f"{file_dir}/inputs/{filename}", "r") as input_file:
            inputs = yaml.safe_load(input_file)
        with open(f"{file_dir}/../ml_train_{inputs['model_name']}.py", "w") as f:
            f.write(template.render(inputs))