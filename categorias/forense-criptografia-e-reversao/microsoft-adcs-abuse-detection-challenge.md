# Microsoft ADCS Abuse Detection Challenge

Guia da sala [Microsoft ADCS Abuse Detection Challenge](https://tryhackme.com/room/microsoftadcsabusedetectionchallenge). A análise usa a coleção de triagem em `Artifacts` no compartilhamento SMB da IR-Storage. A Kali local conectada à VPN consegue ler essa coleção; não é necessário iniciar a DefenseBox quando as ferramentas locais estão disponíveis.

## 1. Preservar e organizar as evidências

Inicie a Lab Machine e anote seu IP. Acesse o compartilhamento com as credenciais fornecidas na sala. Mantenha a montagem em somente leitura, copie os artefatos que for analisar e separe-os por host: estação de marketing, estação de desenvolvimento, controlador de domínio e CA. Leia `ca-view.csv` como UTF-16. Ele contém `Serial Number`, `Requester Name`, `Caller Name` e horário de emissão.

Para processar EVTX na Kali, `python-evtx` permite iterar registros e extrair `SystemTime`, `EventID` e campos `EventData`:

```python
from Evtx.Evtx import Evtx
from xml.etree import ElementTree as ET

with Evtx('Microsoft-Windows-Sysmon%254Operational.evtx') as log:
    for record in log.records():
        root = ET.fromstring(record.xml())
        event_id = root.find('{*}System/{*}EventID').text
        data = {x.attrib.get('Name'): x.text
                for x in root.findall('.//{*}EventData/{*}Data')}
        if event_id == '1':
            print(data.get('Image'), data.get('CommandLine'), data.get('User'))
```

## 2. Reconstruir a cadeia inicial

Na estação de marketing, filtre o Sysmon Event ID 1 para processos iniciados pelo usuário e examine a árvore de `ParentImage`. Um executável com extensão dupla em `Downloads` dispara consultas de conta, baixa ferramentas e executa Kerberoasting. O comando do Rubeus mostra a conta de serviço visada; a linha do PsExec mostra o host de destino da tentativa malsucedida. Correlacione os horários com os eventos de logon do host e do DC.

Ainda no Sysmon, decodifique os comandos PowerShell em Base64 como UTF-16LE. Eles mostram alterações na configuração de um template de certificado. Compare o template antes e depois da mudança, procurando permissões de inscrição, SAN fornecido no pedido e mapeamento forte de identidade. O primeiro certificado com SAN privilegiado falha; um evento do KDC no log `System` do DC indica a rejeição. A emissão posterior incorpora o vínculo correto e permite PKINIT.

## 3. Relacionar certificados e persistência

Cruze o certificado usado no primeiro logon privilegiado (`Security`, Event ID 4768) com `Serial Number` na base da CA. Separe o nome do titular do campo `Caller Name`: esse campo identifica quem realmente fez a solicitação. Nos logs da CA, procure alterações de registro que afetem extensões de todos os certificados e eventos de início e conclusão do backup do Certificate Services. A mudança pode não produzir um evento de auditoria da própria CA; por isso, também consulte os hives de registro coletados.

Após o backup, examine outro 4768 do administrador vindo de IP incomum. Compare seu serial com **todos** os seriais em `ca-view.csv`. Um serial ausente da base da CA, apesar de aceito pelo KDC, aponta para certificado forjado com a chave da autoridade. O reset de senha não revoga esse certificado; é preciso investigar a cadeia de confiança e a chave da CA.

Se o parser EVTX omitir um registro, preserve o arquivo e procure strings UTF-16 no log bruto para confirmar a associação entre conta, IP, CA e serial. Uma string isolada não basta: use o contexto adjacente e o comprimento esperado para distinguir serial de thumbprint. Não publique seriais ou nomes de contas como respostas prontas.

## 4. Conferência

Monte a linha do tempo em UTC, validando cada resposta contra pelo menos dois artefatos quando possível. Verifique 100% de progresso e desligue a Lab Machine. Desmonte o compartilhamento e apague as cópias temporárias ao terminar.
