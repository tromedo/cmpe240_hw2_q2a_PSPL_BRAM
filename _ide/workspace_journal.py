# 2026-03-21T21:36:44.908048400
import vitis

client = vitis.create_client()
client.set_workspace(path="hw2_2a_fresh")

platform = client.create_platform_component(name = "platform",hw_design = "$COMPONENT_LOCATION/../top.xsa",os = "standalone",cpu = "ps7_cortexa9_0",domain_name = "standalone_ps7_cortexa9_0",compiler = "gcc")

comp = client.create_app_component(name="app_component",platform = "$COMPONENT_LOCATION/../platform/export/platform/platform.xpfm",domain = "standalone_ps7_cortexa9_0")

platform = client.get_component(name="platform")
status = platform.build()

comp = client.get_component(name="app_component")
comp.build()

status = platform.build()

comp.build()

client.delete_component(name="app_component")

client.delete_component(name="componentName")

comp = client.create_app_component(name="hello_world",platform = "$COMPONENT_LOCATION/../platform/export/platform/platform.xpfm",domain = "standalone_ps7_cortexa9_0",template = "hello_world")

status = platform.build()

status = platform.build()

comp = client.get_component(name="hello_world")
comp.build()

