@startuml
map sch {
CAD => Kicad
}
map sch2img {
plotkicadsch => svg
Inkscape => png
}
diamond dia1
map img {
svg => web
png => pdf
}
diamond dia2
object web
object pdf
object txt

sch  --> dia1
sch2img  --> dia1
dia1 --> img
img --> dia2
txt --> dia2
dia2 --> web
dia2 --> pdf

txt : name = "jekyll .md"
web : post = "jekyll"
pdf : card = "48 cards"
pdf : poster = "1 poster"
@enduml