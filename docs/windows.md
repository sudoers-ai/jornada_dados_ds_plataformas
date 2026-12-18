# 🪟 Preparando o Windows

> ⬅️ [README principal](../README.md)

Este repositório roda em Linux. No Windows, isso se resolve com o **WSL2**: um Linux de
verdade dentro do Windows, mantido pela Microsoft. Você prepara uma vez e usa na
disciplina inteira. São quatro passos, cerca de 20 minutos.

| Passo | O que instala | Onde |
|---|---|---|
| 1 | WSL2 com Ubuntu | PowerShell |
| 2 | Docker Desktop, ligado ao WSL | Windows |
| 3 | `make` e `git` | terminal do Ubuntu |
| 4 | O repositório | terminal do Ubuntu |

> ⚠️ **A regra que evita quase todos os problemas:** depois do passo 1, **todos os
> comandos da trilha são digitados no terminal do Ubuntu**, nunca no PowerShell.

## Passo 1 — Instalar o WSL2 com Ubuntu

Abra o **PowerShell como administrador** e rode:

```powershell
wsl --install
```

**Reinicie o computador.** O Ubuntu abre sozinho e pede um **usuário e uma senha do
Linux** (anote a senha; ao digitá-la nada aparece na tela — é normal). Confira:

```powershell
wsl -l -v
```

Tem que aparecer o Ubuntu com **VERSION 2**. Se vier `VERSION 1`, rode
`wsl --set-version Ubuntu 2`.

## Passo 2 — Instalar o Docker Desktop

1. Baixe e instale o **Docker Desktop para Windows**: https://www.docker.com/products/docker-desktop
2. Abra-o e espere a baleia parar de se mexer.
3. **Settings → General**: confirme **Use the WSL 2 based engine**.
4. **Settings → Resources → WSL Integration**: ligue a chave do **Ubuntu** e **Apply & restart**.

Confira, **no terminal do Ubuntu**:

```bash
docker --version
docker compose version
```

> O Docker Desktop precisa estar **aberto** sempre que você trabalhar na disciplina.

## Passo 3 — Instalar o `make` e o `git`

```bash
sudo apt update && sudo apt install -y make git
```

## Passo 4 — Baixar o repositório no lugar certo

```bash
cd ~
git clone https://github.com/sudoers-ai/jornada_dados_ds_plataformas.git
cd jornada_dados_ds_plataformas
```

> ⚠️ **Clone dentro do Linux (`~`), e não numa pasta do Windows (`/mnt/c/...`).** O Docker
> fica muito mais lento com arquivos do disco do Windows, e os finais de linha podem
> quebrar os scripts.

Pronto. Volte ao README e rode `make verificar`.

## Dicas para o dia a dia

* **Abrir o JupyterLab:** no navegador do Windows, **http://localhost:9388**. Você não
  instala Python nem Spark no Windows — tudo roda dentro do container.
* **Colar no terminal:** `Ctrl+Shift+V` ou botão direito do mouse.
* **Ao fim da aula:** `make derruba` para o container e mantém o seu progresso.

## 🆘 Problemas comuns no Windows

| O que apareceu | O que fazer |
|---|---|
| `make: command not found` | Você está no PowerShell, ou pulou o passo 3. Abra o **Ubuntu** |
| `Cannot connect to the Docker daemon` | O Docker Desktop está fechado. Abra e espere a baleia parar |
| `wsl --install` não reconhecido | Rode o Windows Update e tente de novo |
| Erro de virtualização | Ligue *Intel VT-x* / *AMD-V* (ou *SVM*) no BIOS |
| Tudo muito lento | O repositório está em `/mnt/c/...`. Rode `pwd`; se começar com `/mnt/`, clone de novo dentro de `~` |
| `$'\r': command not found` | Finais de linha do Windows. Clone de novo pelo terminal do Ubuntu |
| `address already in use` no `make subir` | Outro programa usa a porta 9388. Abra `.env` (`nano .env`), troque `PORTA_JUPYTER=9388` por `9390`, salve e rode de novo |
| `localhost:9388` não abre | O JupyterLab ainda sobe. `make status` e espere ficar pronto |

Não resolveu? Rode `make diagnostico`, copie a saída e mande ao instrutor.
