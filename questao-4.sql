SELECT c.nome as clientes,
p.assunto as processos, p.data_abertura as data_abertura
from processos p 
join clientes c on p.id_cliente = c.id_cliente
where extract(year from p.data_abertura) = 2023 and c.estado = 'SP'