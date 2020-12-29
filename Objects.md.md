@startuml
object sch
object bin
diamond dia1
object img
diamond dia2
object web
object pdf
object txt

sch  --> dia1
bin  --> dia1
dia1 --> img
img --> dia2
txt --> dia2
dia2 --> web
dia2 --> pdf

sch : name = "kicad"
img : name = "svg & png"
txt : name = "jekyll .md"
bin : png = "inkscape"
bin : svg = "plotkicadsch"
web : post = "jekyll"
pdf : card = "48 cards"
pdf : poster = "1 poster"
@enduml