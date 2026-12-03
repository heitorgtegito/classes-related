import streamlit as st
import pandas as pd
import time
from service import Service
from datetime import datetime

class ManterAtendimentoUI:
    def main():
        st.subheader("Cadastro de Atendimentos")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterAtendimentoUI.listar()
        with tab2: ManterAtendimentoUI.inserir()
        with tab3: ManterAtendimentoUI.atualizar()
        with tab4: ManterAtendimentoUI.excluir()
    def listar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: st.write("Nenhum atendimento cadastrado")
        else:
            list_dic = []
            for obj in atendimentos:
                horario = Service.horario_listar_id(obj.get_id_horario())
                profissional = Service.profissional_listar_id(horario.get_id_profissional())
                list_dic.append({"id": obj.get_id(), "data": obj.get_data(), "queixa_principal": obj.get_queixa_principal(), "historico_saude": obj.get_historico_saude(), "avaliacao": obj.get_avaliacao(), "prescricao": obj.get_prescricao(), "profissional": profissional.get_nome()})
            df = pd.DataFrame(list_dic)
            st.dataframe(df)
    def inserir():
        horarios_disponiveis = []
        servicos = Service.servico_listar()
        for i in Service.horario_listar():
            if i.get_confirmado() == True: horarios_disponiveis.append(i)
        if len(horarios_disponiveis) == 0: st.write("Nenhum atendimento disponível")
        else:
            data_atendimento = st.selectbox("Informe a data do atendimento", horarios_disponiveis)
            queixa_principal = st.text_input("Informe a queixa principal")
            historico_saude = st.text_area("Informe o histórico de saúde")
            avaliacao_clinica = st.text_area("Informe a avaliação clínica do paciente")
            prescricao = st.text_input("Informe a prescrição médica")

            if "id_atendimento" not in st.session_state:
                if st.button("Abrir Atendimento"):
                    atendimento = Service.atendimento_inserir(data_atendimento, queixa_principal, historico_saude, avaliacao_clinica, prescricao, data_atendimento.get_id())
                    st.session_state["id_atendimento"] = atendimento.get_id()
                    st.success("Atendimento aberto com sucesso")
                    time.sleep(2)
                    st.rerun()
            else:
                id_atendimento = st.session_state["id_atendimento"]
                st.subheader("Serviços Realizados")
                with st.container(border=True):
                    servico_realizado = st.selectbox("Informe o(s) serviço(s) realizado(s)", servicos)
                    quantidade = st.number_input("Informe a quantidade de serviços realizados", min_value=0, step=1)
                    if st.button("Adicionar Serviços"):
                        Service.atendimentoitem_inserir(quantidade, servico_realizado.get_valor(), id_atendimento, servico_realizado.get_id())
                        Service.atendimento_valor(id_atendimento)
                        st.success("Serviço adicionado com sucesso")
                    Service.atendimentoitem_listar()
                if st.button("Inserir"):
                    a = Service.atendimento_listar_id(id_atendimento)
                    id_atendimento = st.session_state["id_atendimento"]
                    id_horario = data_atendimento.get_id()
                    Service.horario_excluir(id_horario)
                    Service.atendimento_atualizar(id_atendimento,data_atendimento.get_data(),queixa_principal,historico_saude,avaliacao_clinica,prescricao,id_horario, a.get_total(), a.get_pago())
                    del st.session_state["id_atendimento"]

                    st.success("Atendimento registrado com sucesso")
                    time.sleep(2)
                    st.rerun()
    def atualizar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: st.write("Nenhum atendimento cadastrado")
        else:
            atendimento_velho = st.selectbox("Informe o atendimento a ser alterado", atendimentos)
            horarios_disponiveis = []
            servicos = Service.servico_listar()
            for i in Service.horario_listar():
                if i.get_confirmado() == True: horarios_disponiveis.append(i)
            if len(horarios_disponiveis) == 0: st.write("Nenhum atendimento disponível")
            else:
                data_atendimento = st.selectbox("Informe a nova data do atendimento", horarios_disponiveis)
                queixa_principal = st.text_input("Informe a nova queixa principal")
                historico_saude = st.text_area("Informe o novo histórico de saúde")
                avaliacao_clinica = st.text_area("Informe a nova avaliação clínica do paciente")
                prescricao = st.text_input("Informe a nova prescrição médica")

                if "id_atendimento" not in st.session_state:
                    if st.button("Abrir Atendimento"):
                        atendimento = Service.atendimento_atualizar(atendimento_velho.get_id(),data_atendimento, queixa_principal, historico_saude, avaliacao_clinica, prescricao, data_atendimento.get_id())
                        st.session_state["id_atendimento"] = atendimento.get_id()
                        st.success("Atendimento aberto com sucesso")
                        time.sleep(2)
                        st.rerun()
                else:
                    id_atendimento = st.session_state["id_atendimento"]
                    st.subheader("Serviços Realizados")
                    with st.container(border=True):
                        servico_realizado = st.selectbox("Informe o(s) novo(s) serviço(s) realizado(s)", servicos)
                        quantidade = st.number_input("Informe a nova quantidade de serviços realizados", min_value=0, step=1)
                        if st.button("Adicionar Novos Serviços"):
                            Service.atendimentoitem_inserir(quantidade, servico_realizado.get_valor(), id_atendimento, servico_realizado.get_id())
                            Service.atendimento_valor(id_atendimento)
                            st.success("Serviço adicionado com sucesso")
                        Service.atendimentoitem_listar()
                    if st.button("Atualizar"):
                        a = Service.atendimento_listar_id(id_atendimento)
                        id_atendimento = st.session_state["id_atendimento"]
                        id_horario = data_atendimento.get_id()
                        Service.horario_excluir(id_horario)
                        Service.atendimento_atualizar(id_atendimento,data_atendimento.get_data(),queixa_principal,historico_saude,avaliacao_clinica,prescricao,id_horario, a.get_total(), a.get_pago())
                        del st.session_state["id_atendimento"]

                        st.success("Atendimento registrado com sucesso")
                        time.sleep(2)
                        st.rerun()
    def excluir():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: st.write("Nenhum atendimento cadastrado")
        else: 
            op = st.selectbox("Exclusão de Atendimentos", atendimentos)
            if st.button("Excluir"): 
                id = op.get_id()
                Service.atendimento_excluir(id)
                st.success("Atendimento excluído com sucesso")

