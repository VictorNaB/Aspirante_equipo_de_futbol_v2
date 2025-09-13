def EsEntero(numero):
    esEntero=None
    try:
        representacionentera=int(numero)
        esEntero=True
    except:
        esEntero=False
    
    return esEntero


def EsBisiesto(año):
    bisiesto=None
    if año % 4 == 0 and (año % 100 != 0 or año % 400 == 0):
         bisiesto=True
    else:
         bisiesto=False
    
    
    return bisiesto

def EsFlotante(numero):
    esFlotante=None
    try:
        representacionfloat=float(numero)
        esFlotante=True
    except:
        esFlotante=False
    
    return esFlotante
