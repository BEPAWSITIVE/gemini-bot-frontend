import streamlit as st
from api_utils import get_api_response

def display_chat_interface():
    """
    Display the main chat interface with message history and input handling
    """
    # Display chat message history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle new user input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get API response from Gemini backend
        with st.spinner("🤖 Thinking..."):
            response = get_api_response(
                prompt, 
                st.session_state.session_id, 
                st.session_state.model
            )

        if response:
            # Update session ID if provided in response
            if 'session_id' in response:
                st.session_state.session_id = response['session_id']
            
            # Extract the answer from response
            answer = response.get('answer', 'No response received')
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": answer})
            
            # Display assistant response
            with st.chat_message("assistant"):
                st.markdown(answer)
            
            # Display additional details in expandable section
            with st.expander("📋 Response Details"):
                st.subheader("Generated Answer")
                st.code(answer, language="markdown")
                
                if 'model' in response:
                    st.subheader("Model Used")
                    st.code(response['model'])
                
                if 'session_id' in response:
                    st.subheader("Session ID")
                    st.code(response['session_id'])
                
                # Display any additional metadata if available
                if 'metadata' in response:
                    st.subheader("Additional Metadata")
                    st.json(response['metadata'])
                    
        else:
            # Handle API failure
            error_message = "❌ Failed to get a response from the API. Please try again or check your connection."
            st.session_state.messages.append({"role": "assistant", "content": error_message})
            
            with st.chat_message("assistant"):
                st.error(error_message)

def clear_chat_history():
    """
    Clear the chat history and reset session messages
    """
    st.session_state.messages = []
    st.session_state.session_id = None
    st.success("Chat history cleared! 🧹")

# Optional: Add a function to display chat controls (clear button, etc.)
def display_chat_controls():
    """
    Display additional chat controls like clear button
    """
    col1, col2 = st.columns([1, 6])
    
    with col1:
        if st.button("🗑️ Clear Chat", help="Clear all conversation history"):
            clear_chat_history()
    
    with col2:
        if st.session_state.session_id:
            st.caption(f"Session ID: {st.session_state.session_id}")

# If you want to use the chat controls, you can call this function in your main app
# For now, I've kept it separate so you can choose whether to include it