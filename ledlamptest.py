import pyvisa
rm = pyvisa.ResourceManager("@py")
ports = rm.list_resources()
device = rm.open_resource(
    "( 0)ASRL28::INSTR", read_termination="\r\n", write_termination="\n"
)
device.query("*IDN?")