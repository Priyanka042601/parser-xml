import xml.etree.ElementTree as ET

tree=ET.parse('xml_file.xml')
root=tree.getroot()

print(root.tag)
print(root.attrib)

for child in root:
    print(child.tag)

print(root[0][1].text)

root[0][1].text='400.20'
tree.write('xml_file.xml')