class Paginacao:
    def __init__(self, pagina: int, por_pagina: int):
        if pagina <= 0 :
            pagina = 1
        if por_pagina <= 0 :
                    por_pagina = 10
        
        self,
        self.pagina = pagina
        self.por_pagina = por_pagina