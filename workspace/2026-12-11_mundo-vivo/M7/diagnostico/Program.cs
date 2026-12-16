using System.Globalization;
using MV.Nucleo.Historias;
using MV.Nucleo.Partidas;
using MV.Nucleo.Asentamientos;

CultureInfo.DefaultThreadCurrentCulture = CultureInfo.InvariantCulture;
if (args.Length < 2) throw new ArgumentException("M7 <directorio nuevo> <semilla> [semilla ...]");
var seeds = args.Skip(1).Select(ulong.Parse).Distinct().ToArray();
if (!Directory.Exists("Datos/mundo")) throw new DirectoryNotFoundException("Ejecutar en la raíz del repositorio");
if (Directory.Exists(args[0])) throw new IOException("Usa una carpeta nueva");
Directory.CreateDirectory(args[0]);
Parallel.ForEach(seeds, new ParallelOptions { MaxDegreeOfParallelism = 3 }, seed =>
{
    foreach (var role in Enum.GetValues<Perfil>())
    {
        var data = DatosJuego.Cargar((c,t) => File.ReadAllText(Path.Combine("Datos", c, t + ".csv")));
        var game = Partida.Crear(data, new OpcionesPartida {
            Semilla = seed, Tamano = "pequeno", Forma = "continente", Anios = 60,
            Inicio = role switch { Perfil.Fundador or Perfil.Acogida or Perfil.Paga or Perfil.PagaAcoge => TipoInicio.Fundador,
                Perfil.Guerrero => TipoInicio.Soldado, _ => TipoInicio.SinBando }
        });
        using var output = new StreamWriter(Path.Combine(args[0], $"{seed}-{role}.csv"));
        var cam=new Campana(game,role); cam.Run(output);
        File.WriteAllText(Path.Combine(args[0], $"{seed}-{role}.diag.txt"), cam.Diag());
        Console.WriteLine($"{seed} {role} {game.Grupo.Dinero:F1}");
    }
});

enum Perfil { Mercader, Guerrero, Fundador, Mixto, Acogida, Reserva, Paga, PagaAcoge }

sealed class Campana(Partida p, Perfil role)
{
    int compras, ventas, viajes, reclutas, peleas, victorias, caidas, encargos;
    int acogidas, salidas, muertes, ataques;
    readonly HashSet<int> vistos = new(), nuevos = new();
    int destino = -1;
    readonly string[] plan = ["campo","casa","almacen","taller","casa","campo","casa","casa"];
    readonly int origen = p.Dia;
    readonly int bajasIniciales = p.Historia.Personajes.Count(x => !x.Vivo);
    readonly int guerrasIniciales = p.Historia.Guerras.Count;
    bool Vivo => p.Arranque.Jugador.Vivo;
    public readonly Dictionary<string,double> F = new();
    public readonly List<string> L = new();
    int diasEjercito, diasGuerraBando, diasLibre, diasCompania, pendientes;
    double D0 => p.Grupo.Dinero;
    void T(string k, Action a){ double b=p.Grupo.Dinero; a(); F[k]=F.GetValueOrDefault(k)+p.Grupo.Dinero-b; }
    void Ev(string s){ L.Add($"d{p.Dia-origen} {s}"); }
    public string Diag(){
        var sb=new System.Text.StringBuilder();
        foreach(var kv in F.OrderBy(k=>k.Key)) sb.AppendLine($"FLUJO {kv.Key} {kv.Value:F1}");
        sb.AppendLine($"SOLDADO ejercito={diasEjercito} compania={diasCompania} libre={diasLibre} guerra_bando={diasGuerraBando} pendientes={pendientes} faccion={p.Arranque.Jugador.Faccion}");
        var a=p.Pueblo; var h=p.Historia;
        if(a!=null){
          int asal=0,def=0; foreach(var he in h.Cronica.Hechos){ if(he.Dia<origen||he.Lugar!=a.Lugar) continue; if(he.Tipo==MV.Nucleo.Mundo.TipoHecho.AsaltoPueblo) asal++; if(he.Tipo==MV.Nucleo.Mundo.TipoHecho.PuebloDefendido) def++; }
          foreach(var g in h.Cronica.Hechos.Where(he=>he.Dia>=origen&&he.Lugar==a.Lugar).GroupBy(he=>he.Tipo)) sb.AppendLine($"HECHO {g.Key} {g.Count()}");
          foreach(var he in h.Cronica.Hechos.Where(he=>he.Dia>=origen&&he.Lugar==a.Lugar&&(he.Tipo==MV.Nucleo.Mundo.TipoHecho.AsaltoPueblo||he.Tipo==MV.Nucleo.Mundo.TipoHecho.PuebloDefendido))) sb.AppendLine($"ASALTO d{he.Dia-origen} {he.Tipo} {he.Texto}");
          sb.AppendLine($"PUEBLO asaltos_entran={asal} defendidos={def} arcas={a.Arcas:F0} ninos={a.Ninos.Count} vecinos={a.Vecinos}");
        }
        foreach(var x in L) sb.AppendLine(x);
        return sb.ToString();
    }

    public void Run(TextWriter writer)
    {
        writer.WriteLine("semilla,perfil,mes,dia,vivo,dinero,carga_kg,banda,poblacion,edificios,guerras_activas,guerras_nuevas,muertes_mundo,compras,ventas,viajes,reclutas,peleas,victorias,caidas,encargos,hambre,impago,comida_meses,valor_carga,adultos,acogidas,salidas,muertes_colonos,asaltos");
        Muestra(writer,0);
        for (int mes = 1; mes <= 120; mes++)
        {
            if (Vivo) Decidir();
            for (int d = 1; d <= MV.Nucleo.Mundo.Calendario.DiasMes; d++)
            {
                if (Vivo)
                {
                    T("dia_grupo", ()=>p.AvanzarGrupo(1));
                    Encuentros.Comprobar(p);
                    if (Encuentros.Pendiente(p) != null) T("encuentro", Encuentro);
                    if (Vivo && destino >= 0 && !p.Grupo.Viajando)
                    {
                        if (Acciones.MercadoAqui(p,out _)?.Id == destino) { viajes++; T("venta", Vender); }
                        destino = -1;
                    }
                }
                var a=p.Pueblo;
                if (a!=null) foreach(var c in a.Colonos) vistos.Add(c.PersonajeId);
                { var m=p.Grupo.Modo; if(m==ModoGrupo.Ejercito) diasEjercito++; else if(m==ModoGrupo.Libre) diasLibre++; else diasCompania++;
                  int f=p.Arranque.Jugador.Faccion; if(f>=0 && p.Historia.Guerras.Any(g=>g.Activa && (g.Atacantes.Contains(f)||g.Defensores.Contains(f)))) diasGuerraBando++; }
                T("dia_vivir", ()=>p.Vivir(p.Dia+d));
                if (a!=null)
                {
                    foreach (var id in vistos.Where(id=>!a.Colonos.Exists(c=>c.PersonajeId==id)).ToArray())
                    {
                        vistos.Remove(id);
                        salidas++;
                        var pj=p.Historia.Personajes[id];
                        if (!pj.Vivo) muertes++;
                        Ev($"SALE {(pj.Vivo?"vivo:"+pj.Cargo:"muere:"+pj.CausaMuerte)} edad={p.Historia.Edad(pj)} adultos_quedan={a.Colonos.Count} comida={Crecer.MesesDeComida(p,a):F2}");
                    }
                    foreach (var v in a.Visitas)
                    {
                        if (!v.Pendiente) continue;
                        if (v.Tipo==Asaltos.Tipo && nuevos.Add(v.Id)) ataques++;
                        if (Vivo && (role is Perfil.Paga or Perfil.PagaAcoge) && v.Tipo==Reclamaciones.Tipo && Reclamaciones.PuedePagar(p,v,out _) && Reclamaciones.Responder(p,v,true)) Ev("PAGA tributo");
                        if (Vivo && (role is Perfil.Paga or Perfil.PagaAcoge) && v.Tipo==Asaltos.Tipo && v.Pendiente && Asaltos.PuedePagar(p,v,out _) && Asaltos.Pagar(p,v)) Ev("PAGA asalto "+v.Motivo);
                        if (Vivo && (role==Perfil.Acogida||role==Perfil.PagaAcoge) && v.Tipo==Llegadas.Tipo &&
                            Llegadas.PuedeAcoger(p,v,out _) && Llegadas.Responder(p,v,true)) acogidas++;
                    }
                }
            }
            T("mes_paga_y_otros", ()=>p.AvanzarMes());
            if (BatallasEjercito.Pendiente(p) != null) { pendientes++; T("batalla_ejercito", ()=>Batalla(BatallasEjercito.Resolver(p))); }
            if (p.Dia-origen != mes*MV.Nucleo.Mundo.Calendario.DiasMes || p.Hoy != p.Dia)
                throw new InvalidOperationException("Reloj desincronizado");
            if(role is Perfil.Mixto or Perfil.Reserva or Perfil.Guerrero) Ev($"MES {mes} dinero={p.Grupo.Dinero:F0} banda={TuBanda.Gente(p)} paga={TuBanda.PagaMes(p):F0} modo={p.Grupo.Modo} sinpaga={p.Banda.MesesSinPaga} hambre={p.Banda.MesesConHambre}");
            Muestra(writer,mes);
        }
    }

    void Muestra(TextWriter w, int mes)
    {
        var h = p.Historia;
        var a = p.Pueblo;
        if (!double.IsFinite(p.Grupo.Dinero)) throw new InvalidOperationException("Saldo no finito");
        w.WriteLine(string.Join(",",p.Opciones.Semilla,role,mes,p.Dia-origen,Vivo?1:0,
            p.Grupo.Dinero.ToString("F4"),Acciones.PesoCarga(p).ToString("F3"),TuBanda.Gente(p),
            a==null?0:Crecer.Gente(p,a),a?.Edificios.Count(e=>e.Nivel>0)??0,
            h.Guerras.Count(g=>g.Fin<0),h.Guerras.Count-guerrasIniciales,
            h.Personajes.Count(x=>!x.Vivo)-bajasIniciales,compras,ventas,viajes,reclutas,peleas,
            victorias,caidas,encargos,p.Banda.MesesConHambre,p.Banda.MesesSinPaga,
            (a==null?0:Crecer.MesesDeComida(p,a)).ToString("F3"),
            p.Grupo.Carga.Select((n,i)=>n*p.Datos.Economia.Productos[i].PrecioBase).Sum().ToString("F3"),
            a?.Colonos.Count??0,acogidas,salidas,muertes,ataques));
    }

    void Batalla(ResultadoEscaramuza r)
    {
        peleas++;
        if (r.Ganaste) victorias++;
        if (r.Caiste) caidas++;
    }

    void Encuentro()
    {
        var e = Encuentros.Pendiente(p);
        if (role != Perfil.Guerrero && !((role is Perfil.Mixto or Perfil.Reserva) && Encuentros.Tuyos(p)>=Encuentros.BandaDe(p,e).Miembros))
        {
            if (Encuentros.Elegir(p,OpcionEncuentro.Seguir,out _) ||
                Encuentros.Elegir(p,OpcionEncuentro.Pagar,out _) ||
                Encuentros.Elegir(p,OpcionEncuentro.Huir,out _)) return;
        }
        Batalla(Encuentros.Resolver(p));
    }

    void Decidir()
    {
        if (role is Perfil.Fundador or Perfil.Acogida or Perfil.Paga or Perfil.PagaAcoge)
        {
            if (p.Pueblo != null && encargos < plan.Length && p.Pueblo.Edificios.Count(e=>e.EnObra)<2 &&
                Asentamientos.Encargar(p,plan[encargos],out _) != null) encargos++;
            return;
        }
        if (p.Grupo.Viajando || p.Grupo.Modo != ModoGrupo.Libre) return;
        if (role == Perfil.Guerrero)
        {
            var oferta = Acciones.Ofertas(p).FirstOrDefault(o=>o.Tipo==TipoOferta.Alistarse);
            if (oferta!=null && Acciones.Aceptar(p,oferta,out _)) return;
        }
        var actual = Acciones.MercadoAqui(p,out _);
        if (actual != null)
        {
            T("venta", Vender);
            if (role != Perfil.Mercader) Reclutar(actual.Id);
        }
        // Choose among the closest reachable markets. Never teleport or change inventory directly.
        var sitios = p.Historia.Lugares.Where(l=>l.Id!=actual?.Id && p.Economia.MercadoDe(l.Id)>=0)
            .OrderBy(l=>Math.Pow(l.X-p.Grupo.X,2)+Math.Pow(l.Y-p.Grupo.Y,2)).Take(6).ToList();
        if (sitios.Count==0) return;
        int offset = viajes % sitios.Count;
        foreach (var l in sitios.Skip(offset).Concat(sitios.Take(offset)))
        {
            if (!Viaje.IrA(p,l.Celda)) continue;
            destino = l.Id;
            if (actual!=null && role!=Perfil.Guerrero)
            {
                Viaje.Parar(p);
                T("compra_comercio", ()=>Comprar(actual.Id,l.Id));
                if (!Viaje.IrA(p,l.Celda)) throw new InvalidOperationException("Ruta perdida");
            }
            break;
        }
    }

    void Vender()
    {
        for(int i=0;i<p.Grupo.Carga.Length;i++)
            if (p.Grupo.Carga[i]>0 && (role==Perfil.Mercader || p.Datos.Economia.Productos[i].Categoria!="comida") &&
                Acciones.Vender(p,i,p.Grupo.Carga[i],out _)) ventas++;
    }

    void Comprar(int aqui,int alli)
    {
        double beneficio = 0;
        int id = -1, cantidad = 0;
        for(int i=0;i<p.Grupo.Carga.Length;i++)
        {
            if ((role is Perfil.Mixto or Perfil.Reserva) && p.Datos.Economia.Productos[i].Categoria=="comida") continue;
            for(int n=Acciones.MaxCompra(p,aqui,i);n>0;n/=2)
            {
                double coste = Acciones.CosteCompra(p,aqui,i,n);
                if (coste>p.Grupo.Dinero*0.8) continue;
                double margen=Acciones.PagoVenta(p,alli,i,n)-coste;
                if (margen>beneficio) { beneficio=margen; id=i; cantidad=n; }
            }
        }
        if (id>=0 && Acciones.Comprar(p,id,cantidad,out _)) compras++;
    }

    void Reclutar(int aqui)
    {
        if (TuBanda.Gente(p)<5 && (role!=Perfil.Reserva || p.Grupo.Dinero>=150))
        {
            var oferta = TuBanda.Ofertas(p,out _).OrderBy(o=>o.Coste)
                .FirstOrDefault(o=>o.Coste+3*(o.Paga+TuBanda.PagaMes(p))<p.Grupo.Dinero/2);
            double b0=p.Grupo.Dinero; if (oferta!=null && TuBanda.Reclutar(p,oferta,1,out _)) { reclutas++; Ev($"FICHA coste={oferta.Coste:F0} paga={oferta.Paga:F0} dinero={b0:F0}"); } F["fichaje"]=F.GetValueOrDefault("fichaje")+p.Grupo.Dinero-b0;
        }
        int falta=(int)Math.Ceiling(2*TuBanda.ComidaMes(p))-TuBanda.ComidaLlevada(p);
        foreach (var i in Enumerable.Range(0,p.Grupo.Carga.Length)
            .Where(i=>p.Datos.Economia.Productos[i].Categoria=="comida")
            .OrderBy(i=>Acciones.CosteCompra(p,aqui,i,1)))
        {
            if (falta<=0) break;
            int n=Math.Min(falta,Acciones.MaxCompra(p,aqui,i));
            double c0=p.Grupo.Dinero; if (n>0 && Acciones.Comprar(p,i,n,out _)) falta-=n; F["comida_banda"]=F.GetValueOrDefault("comida_banda")+p.Grupo.Dinero-c0;
        }
    }
}
