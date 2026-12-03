from .base import *
from ...output_functions import *
import json
import re

_NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def linecode_differences(props_a, props_b, rel_tol=1e-9):
    """Names of the LineCode properties whose values differ, compared numerically
    ("[0.1 0.2 | 0.2 0.1]" equals "[0.10 0.2|0.2 0.1]"); "mode" is compared as text."""
    differences = []
    for key in sorted(set(props_a) | set(props_b)):
        a, b = str(props_a.get(key, "")), str(props_b.get(key, ""))
        if key == "mode":
            if a != b:
                differences.append(key)
            continue
        na, nb = [float(n) for n in _NUMBER.findall(a)], [float(n) for n in _NUMBER.findall(b)]
        if len(na) != len(nb) or any(abs(x - y) > rel_tol * max(1.0, abs(x), abs(y)) for x, y in zip(na, nb)):
            differences.append(key)
    return differences

class Line(TwoTerminal):
    """ Converted component class. """

    def __init__(self, converted_comp_type, name, circuit, tse_properties, tse_component):
        self.type = converted_comp_type
        self.name = name
        self.circuit = circuit

        # Some TSE components require more than one instance/class
        self.created_instances_list = [self]

        # Number of phases
        self.num_phases = self.define_number_of_phases(self, tse_properties, tse_component)
        # Number of buses
        self.num_buses = self.define_number_of_buses(self, tse_properties, tse_component)
        # Floating neutral
        self.floating_neutral = self.is_neutral_floating(self, tse_properties, tse_component)

        # Get bus connections list
        self.buses = return_bus_connections(
            tse_component,
            self.num_buses,
            self.num_phases if self.num_phases <= 3 else 3,
            self.floating_neutral,
        )

        # Filter unused TSE properties and create new ones
        self.new_format_properties = self.create_new_format_properties_dict(self, tse_properties, tse_component)

        # Run parent initialization code
        super().__init__(name, circuit, self.buses, dss_properties=self.new_format_properties)

        # Create monitoring lines
        create_monitors(self, tse_properties, tse_component)

        # Apply extra necessary conversion steps
        self.extra_conversion_steps(self, tse_properties, tse_component)

    @staticmethod
    def create_new_format_properties_dict(self, tse_properties, tse_component):
        """ Filters unused TSE properties and creates new ones. Returns a dictionary with the new properties. """

        if tse_properties['input_type'] == "LineCode":
            new_format_properties = {"LineCode": tse_properties['selected_object'],
                                     "Length": tse_properties['Length']}

        elif tse_properties['input_type'] == "Matrix":
            tse_props_copy = dict(tse_properties)
            for p in ["rmatrix", "xmatrix", "cmatrix"]:
                tse_props_copy[p] = convert_matrix_format(tse_props_copy[p], self.num_phases)
            new_format_properties = {k: v for k, v in tse_props_copy.items() if
                                     k in ["Length", "rmatrix", "xmatrix", "cmatrix"]}
        else:
            new_format_properties = {k: v for k, v in tse_properties.items() if
                                     k in ["Length", "R1", "R0", "X1", "X0"]}
            new_format_properties["C1"] = tse_properties["dC1"]
            new_format_properties["C0"] = tse_properties["dC0"]

        # Specify the base frequency if not inheriting the global value

        if tse_properties['global_basefreq'] == "False":
            new_format_properties["baseFreq"] = tse_properties['baseFreq']
        return new_format_properties

    @staticmethod
    def define_number_of_phases(self, tse_properties, tse_component):
        """ Returns the number of phases of the component. """

        num_phases = int(tse_properties.get('phases', '3'))

        return num_phases

    @staticmethod
    def define_number_of_buses(self, tse_properties, tse_component):
        """ Returns the number of buses the component is connected to. """

        num_buses = 2

        return num_buses

    @staticmethod
    def is_neutral_floating(self, tse_properties, tse_component):
        """ Floating neutrals connect to an unused bus node """

        return False

    @staticmethod
    def extra_conversion_steps(self, tse_properties, tse_component):
        """ Applies extra necessary conversion steps. """

        # Check the if the provided linecode (selected_object) exists.
        # If not, create a new linecode object.
        if tse_properties['input_type'] == "LineCode":

            if tse_properties['obj_mode'] == "symmetrical":
                linecode_props = {
                    "r1": tse_properties['R1'],
                    "r0": tse_properties['R0'],
                    "x1": tse_properties['X1'],
                    "x0": tse_properties['X0'],
                    "c1": tse_properties['dC1'],
                    "c0": tse_properties['dC0'],
                    "phases": tse_properties['phases'],
                    "mode": "symmetrical"
                }
            else:
                linecode_props = {
                    "rmatrix": tse_properties['rmatrix'],
                    "cmatrix": tse_properties['cmatrix'],
                    "xmatrix": tse_properties['xmatrix'],
                    "phases": tse_properties['phases'],
                    "mode": "matrix"
                }

            # The model is the source of truth: the first line using a LineCode defines it for
            # this conversion, and every other line using the same name must carry the same values.
            registry = self.circuit.model_linecodes
            key = tse_properties["selected_object"].upper()
            if key in registry:
                first_name, first_props, first_line = registry[key]
                differences = linecode_differences(first_props, linecode_props)
                if differences:
                    raise Exception(
                        f"Lines {first_line} and {self.name} both use LineCode {first_name}, but their "
                        f"{', '.join(differences)} differ. Lines that share a LineCode must carry the same "
                        f"per-length values (only their length and connections may differ).")
                return
            registry[key] = (tse_properties["selected_object"], linecode_props, self.name)

            from .linecode import LineCode

            new_linecode = LineCode(converted_comp_type="LINECODE",
                                    name=tse_properties["selected_object"],
                                    circuit=self.circuit,
                                    tse_properties=linecode_props,
                                    tse_component=None)
            self.created_instances_list.append(new_linecode)

            # Keep the General Objects store (used by the LineCode dialog) in sync with the model
            obj_json_file = self.circuit.simulation_parameters.get("dss_data_path").joinpath("general_objects.json")
            general_objects = {"loadshapes": {}, "linecodes": {}}
            if obj_json_file.is_file():
                with open(obj_json_file, 'r') as f:
                    general_objects = json.load(f)
            saved_linecodes = general_objects.get("linecodes") or {}
            for name in [n for n in saved_linecodes if n.upper() == key]:
                saved_linecodes.pop(name)
            saved_linecodes[tse_properties["selected_object"]] = linecode_props
            general_objects["linecodes"] = saved_linecodes
            obj_json_file.parent.mkdir(parents=True, exist_ok=True)
            with open(obj_json_file, 'w') as f:
                f.write(json.dumps(general_objects, indent=4))

    def output_line(self):
        """ Overrides parent output_line method. """

        if not self.num_phases == 3:
            params = [f'{param}={self.new_format_properties.get(param)}' for param in self.new_format_properties]
            return f'new {self.identifier()} phases={self.num_phases} Bus1={self.buses[0]}' \
                   f'{" Bus2=" + self.buses[1] if len(self.buses) == 2 else ""} {" ".join(params)}\n'
        else:
            return super().output_line()

    def created_component_instances(self):
        """ Some TSE components may result in multiple converted components. """

        return self.created_instances_list
